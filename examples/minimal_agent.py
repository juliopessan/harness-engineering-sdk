from harness_sdk import ExecutionContext, Harness, HarnessRequest
from harness_sdk.defaults import AllowAllPolicy, InMemoryTelemetry


class EchoModel:
    def generate(self, request: HarnessRequest) -> str:
        return f"Processed: {request.content}"


telemetry = InMemoryTelemetry()
harness = Harness(model=EchoModel(), policy=AllowAllPolicy(), telemetry=telemetry)
result = harness.run(
    HarnessRequest(
        content="validate migration mapping",
        context=ExecutionContext(case_id="demo", correlation_id="run-001"),
    )
)
print(result)

