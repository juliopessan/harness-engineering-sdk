"""Provider-neutral retry and circuit-breaker primitives."""

from __future__ import annotations

import asyncio
import time
from collections.abc import Awaitable, Callable
from dataclasses import dataclass
from enum import StrEnum
from typing import TypeVar

T = TypeVar("T")


@dataclass(frozen=True, slots=True)
class RetryPolicy:
    max_attempts: int = 3
    base_delay_seconds: float = 0.25
    max_delay_seconds: float = 4.0

    def delay(self, attempt: int) -> float:
        delay = self.base_delay_seconds * (2.0 ** (attempt - 1))
        return min(delay, self.max_delay_seconds)


class CircuitState(StrEnum):
    CLOSED = "closed"
    OPEN = "open"
    HALF_OPEN = "half_open"


class CircuitOpenError(RuntimeError):
    pass


@dataclass(slots=True)
class CircuitBreaker:
    failure_threshold: int = 5
    recovery_seconds: float = 30.0
    failures: int = 0
    opened_at: float | None = None

    @property
    def state(self) -> CircuitState:
        if self.opened_at is None:
            return CircuitState.CLOSED
        if time.monotonic() - self.opened_at >= self.recovery_seconds:
            return CircuitState.HALF_OPEN
        return CircuitState.OPEN

    def before_call(self) -> None:
        if self.state == CircuitState.OPEN:
            raise CircuitOpenError("circuit is open")

    def record_success(self) -> None:
        self.failures = 0
        self.opened_at = None

    def record_failure(self) -> None:
        self.failures += 1
        if self.failures >= self.failure_threshold:
            self.opened_at = time.monotonic()


async def with_resilience(
    operation: Callable[[], Awaitable[T]],
    retry: RetryPolicy,
    circuit: CircuitBreaker,
    retryable: tuple[type[Exception], ...] = (TimeoutError, ConnectionError),
) -> T:
    circuit.before_call()
    for attempt in range(1, retry.max_attempts + 1):
        try:
            result = await operation()
            circuit.record_success()
            return result
        except retryable:
            circuit.record_failure()
            if attempt == retry.max_attempts or circuit.state == CircuitState.OPEN:
                raise
            await asyncio.sleep(retry.delay(attempt))
    raise RuntimeError("unreachable")
