import asyncio

from harness_sdk import AsyncHarness, ExecutionContext, HarnessRequest
from harness_sdk.defaults import AllowAllPolicy, InMemoryTelemetry


class AsyncEcho:
    async def generate(self, request: HarnessRequest) -> str:
        return request.content.upper()


def test_async_harness() -> None:
    harness = AsyncHarness(AsyncEcho(), AllowAllPolicy(), InMemoryTelemetry())
    result = asyncio.run(harness.run(HarnessRequest("hello", ExecutionContext("case", "corr"))))
    assert result.success
    assert result.output == "HELLO"

