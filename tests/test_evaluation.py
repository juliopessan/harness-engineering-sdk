from harness_sdk import ExecutionContext, HarnessRequest, HarnessResult
from harness_sdk.evaluation import EvaluationCase, evaluate, evaluate_by_slice, passes_thresholds


def test_evaluation_summary() -> None:
    case = EvaluationCase(
        name="exact",
        request=HarnessRequest("x", ExecutionContext("case", "corr")),
        expected="X",
    )
    summary = evaluate(
        [case],
        lambda _: HarnessResult(success=True, output="X"),
        lambda result, expected: result.output == expected,
    )
    assert summary.score == 1.0


def test_slice_thresholds() -> None:
    cases = [
        EvaluationCase("a", HarnessRequest("x", ExecutionContext("case", "1")), "X", "critical"),
        EvaluationCase("b", HarnessRequest("y", ExecutionContext("case", "2")), "Y", "normal"),
    ]
    summary = evaluate_by_slice(
        cases,
        lambda request: HarnessResult(success=True, output=request.content.upper()),
        lambda result, expected: result.output == expected,
    )
    assert passes_thresholds(summary, 1.0, {"critical": 1.0})

