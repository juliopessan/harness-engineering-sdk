from harness_sdk import ExecutionContext, Harness, HarnessError, HarnessRequest, PolicyDecision
from harness_sdk.defaults import AllowAllPolicy, InMemoryTelemetry


class EchoModel:
    def generate(self, request: HarnessRequest) -> str:
        return request.content.upper()


class DenyPolicy(AllowAllPolicy):
    def evaluate_input(self, request: HarnessRequest) -> PolicyDecision:
        return PolicyDecision(False, "blocked")


def request() -> HarnessRequest:
    return HarnessRequest("hello", ExecutionContext("case", "corr"))


def test_successful_run_emits_lifecycle_events() -> None:
    telemetry = InMemoryTelemetry()
    result = Harness(EchoModel(), AllowAllPolicy(), telemetry).run(request())
    assert result.success is True
    assert result.output == "HELLO"
    assert [event for event, _ in telemetry.events] == ["harness.started", "harness.completed"]


def test_denied_input_does_not_call_model() -> None:
    result = Harness(EchoModel(), DenyPolicy(), InMemoryTelemetry()).run(request())
    assert result.success is False
    assert result.error == HarnessError.POLICY_DENIED

