"""Asynchronous harness preserving the synchronous lifecycle contract."""

from __future__ import annotations

import asyncio
from dataclasses import dataclass, field
from typing import Protocol

from harness_sdk.core import HarnessError, HarnessRequest, HarnessResult, PolicyPort, TelemetryPort
from harness_sdk.resilience import CircuitBreaker, CircuitOpenError, RetryPolicy, with_resilience


class AsyncModelPort(Protocol):
    async def generate(self, request: HarnessRequest) -> str: ...


@dataclass(slots=True)
class AsyncHarness:
    model: AsyncModelPort
    policy: PolicyPort
    telemetry: TelemetryPort
    retry: RetryPolicy = field(default_factory=RetryPolicy)
    circuit: CircuitBreaker = field(default_factory=CircuitBreaker)
    timeout_seconds: float = 60.0

    async def run(self, request: HarnessRequest) -> HarnessResult:
        common = {
            "case_id": request.context.case_id,
            "correlation_id": request.context.correlation_id,
        }
        self.telemetry.emit("harness.started", common)
        if not self.policy.evaluate_input(request).allowed:
            self.telemetry.emit("harness.policy_denied", {**common, "stage": "input"})
            return HarnessResult(success=False, error=HarnessError.POLICY_DENIED)

        async def operation() -> str:
            return await asyncio.wait_for(self.model.generate(request), self.timeout_seconds)

        try:
            output = await with_resilience(operation, self.retry, self.circuit)
        except TimeoutError:
            self.telemetry.emit("harness.failed", {**common, "error": "timeout"})
            return HarnessResult(success=False, error=HarnessError.TIMEOUT)
        except CircuitOpenError:
            self.telemetry.emit("harness.failed", {**common, "error": "circuit_open"})
            return HarnessResult(success=False, error=HarnessError.PROVIDER_FAILURE)
        except Exception:
            self.telemetry.emit("harness.failed", {**common, "error": "provider_failure"})
            return HarnessResult(success=False, error=HarnessError.PROVIDER_FAILURE)

        if not self.policy.evaluate_output(request, output).allowed:
            self.telemetry.emit("harness.policy_denied", {**common, "stage": "output"})
            return HarnessResult(success=False, error=HarnessError.POLICY_DENIED)
        self.telemetry.emit("harness.completed", common)
        return HarnessResult(success=True, output=output)
