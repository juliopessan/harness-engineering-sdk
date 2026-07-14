import asyncio

import pytest

from harness_sdk.resilience import CircuitBreaker, CircuitOpenError, RetryPolicy, with_resilience


def test_retry_succeeds_after_transient_failure() -> None:
    attempts = 0

    async def operation() -> str:
        nonlocal attempts
        attempts += 1
        if attempts == 1:
            raise TimeoutError
        return "ok"

    result = asyncio.run(
        with_resilience(operation, RetryPolicy(2, 0, 0), CircuitBreaker(failure_threshold=3))
    )
    assert result == "ok"
    assert attempts == 2


def test_circuit_opens() -> None:
    circuit = CircuitBreaker(failure_threshold=1, recovery_seconds=60)
    circuit.record_failure()
    with pytest.raises(CircuitOpenError):
        circuit.before_call()

