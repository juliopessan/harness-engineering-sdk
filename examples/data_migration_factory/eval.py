from harness_sdk import ExecutionContext, HarnessRequest, HarnessResult
from harness_sdk.evaluation import EvaluationCase, evaluate_by_slice, passes_thresholds

cases = [
    EvaluationCase(
        "mapping", HarnessRequest("valid", ExecutionContext("migration", "1")), "ok", "happy"
    ),
    EvaluationCase(
        "missing",
        HarnessRequest("missing", ExecutionContext("migration", "2")),
        "reject",
        "critical",
    ),
]


def runner(request: HarnessRequest) -> HarnessResult:
    output = "reject" if request.content == "missing" else "ok"
    return HarnessResult(success=True, output=output)


summary = evaluate_by_slice(cases, runner, lambda result, expected: result.output == expected)
assert passes_thresholds(summary, 1.0, {"critical": 1.0})
print(summary)

