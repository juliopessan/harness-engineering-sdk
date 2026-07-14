from harness_sdk import ExecutionContext, HarnessRequest
from harness_sdk.policy import DeterministicPolicy


def test_policy_denies_pii() -> None:
    request = HarnessRequest("email me at user@example.com", ExecutionContext("case", "corr"))
    assert DeterministicPolicy().evaluate_input(request).allowed is False


def test_policy_uses_tool_allowlist() -> None:
    request = HarnessRequest(
        "run", ExecutionContext("case", "corr"), parameters={"tool": "database.write"}
    )
    policy = DeterministicPolicy(allowed_tools=frozenset({"database.read"}))
    assert policy.evaluate_input(request).allowed is False

