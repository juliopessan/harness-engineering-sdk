"""Safe local defaults for examples and tests, not production policy."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field
from typing import Any

from harness_sdk.core import HarnessRequest, PolicyDecision


class AllowAllPolicy:
    def evaluate_input(self, request: HarnessRequest) -> PolicyDecision:
        return PolicyDecision(True, "local example")

    def evaluate_output(self, request: HarnessRequest, output: str) -> PolicyDecision:
        return PolicyDecision(True, "local example")


@dataclass(slots=True)
class InMemoryTelemetry:
    events: list[tuple[str, Mapping[str, Any]]] = field(default_factory=list)

    def emit(self, event: str, attributes: Mapping[str, Any]) -> None:
        self.events.append((event, attributes))

