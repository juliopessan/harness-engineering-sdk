"""Small evaluation primitives usable by local and CI runners."""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Callable, Iterable
from dataclasses import dataclass

from harness_sdk.core import HarnessRequest, HarnessResult


@dataclass(frozen=True, slots=True)
class EvaluationCase:
    name: str
    request: HarnessRequest
    expected: str
    slice: str = "default"


@dataclass(frozen=True, slots=True)
class EvaluationSummary:
    passed: int
    total: int

    @property
    def score(self) -> float:
        return self.passed / self.total if self.total else 0.0


@dataclass(frozen=True, slots=True)
class SlicedEvaluationSummary:
    overall: EvaluationSummary
    slices: dict[str, EvaluationSummary]


def evaluate(
    cases: Iterable[EvaluationCase],
    runner: Callable[[HarnessRequest], HarnessResult],
    scorer: Callable[[HarnessResult, str], bool],
) -> EvaluationSummary:
    items = list(cases)
    passed = sum(scorer(runner(case.request), case.expected) for case in items)
    return EvaluationSummary(passed=passed, total=len(items))


def evaluate_by_slice(
    cases: Iterable[EvaluationCase],
    runner: Callable[[HarnessRequest], HarnessResult],
    scorer: Callable[[HarnessResult, str], bool],
) -> SlicedEvaluationSummary:
    grouped: dict[str, list[EvaluationCase]] = defaultdict(list)
    for case in cases:
        grouped[case.slice].append(case)
    summaries = {name: evaluate(items, runner, scorer) for name, items in grouped.items()}
    return SlicedEvaluationSummary(
        overall=EvaluationSummary(
            passed=sum(summary.passed for summary in summaries.values()),
            total=sum(summary.total for summary in summaries.values()),
        ),
        slices=summaries,
    )


def passes_thresholds(
    summary: SlicedEvaluationSummary,
    overall_minimum: float,
    slice_minimums: dict[str, float],
) -> bool:
    if summary.overall.score < overall_minimum:
        return False
    return all(
        name in summary.slices and summary.slices[name].score >= minimum
        for name, minimum in slice_minimums.items()
    )
