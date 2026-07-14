"""Minimal orchestration runtime with explicit policy and telemetry boundaries."""

from __future__ import annotations

from dataclasses import dataclass

from harness_sdk.core import (
    HarnessError,
    HarnessRequest,
    HarnessResult,
    ModelPort,
    PolicyPort,
    TelemetryPort,
)


@dataclass(slots=True)
class Harness:
    model: ModelPort
    policy: PolicyPort
    telemetry: TelemetryPort

    def run(self, request: HarnessRequest) -> HarnessResult:
        common = {
            "case_id": request.context.case_id,
            "correlation_id": request.context.correlation_id,
        }
        self.telemetry.emit("harness.started", common)

        input_decision = self.policy.evaluate_input(request)
        if not input_decision.allowed:
            self.telemetry.emit("harness.policy_denied", {**common, "stage": "input"})
            return HarnessResult(success=False, error=HarnessError.POLICY_DENIED)

        try:
            output = self.model.generate(request)
        except TimeoutError:
            self.telemetry.emit("harness.failed", {**common, "error": "timeout"})
            return HarnessResult(success=False, error=HarnessError.TIMEOUT)
        except Exception:  # provider details belong in sanitized adapter telemetry
            self.telemetry.emit("harness.failed", {**common, "error": "provider_failure"})
            return HarnessResult(success=False, error=HarnessError.PROVIDER_FAILURE)

        output_decision = self.policy.evaluate_output(request, output)
        if not output_decision.allowed:
            self.telemetry.emit("harness.policy_denied", {**common, "stage": "output"})
            return HarnessResult(success=False, error=HarnessError.POLICY_DENIED)

        self.telemetry.emit("harness.completed", common)
        return HarnessResult(success=True, output=output)

