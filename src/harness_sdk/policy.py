"""Composable deterministic policies evaluated before probabilistic behavior."""

from __future__ import annotations

import re
from dataclasses import dataclass, field

from harness_sdk.core import HarnessRequest, PolicyDecision

_PII_PATTERNS = {
    "email": re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.IGNORECASE),
    "cpf": re.compile(r"\b\d{3}\.?\d{3}\.?\d{3}-?\d{2}\b"),
}


@dataclass(frozen=True, slots=True)
class DeterministicPolicy:
    deny_pii: bool = True
    allowed_tools: frozenset[str] = field(default_factory=frozenset)

    def evaluate_input(self, request: HarnessRequest) -> PolicyDecision:
        if self.deny_pii:
            matched = next(
                (
                    name
                    for name, pattern in _PII_PATTERNS.items()
                    if pattern.search(request.content)
                ),
                None,
            )
            if matched:
                return PolicyDecision(False, f"detected:{matched}")
        requested_tool = request.parameters.get("tool")
        if requested_tool is not None and requested_tool not in self.allowed_tools:
            return PolicyDecision(False, "tool_not_allowed")
        return PolicyDecision(True, "allowed")

    def evaluate_output(self, request: HarnessRequest, output: str) -> PolicyDecision:
        if self.deny_pii and any(pattern.search(output) for pattern in _PII_PATTERNS.values()):
            return PolicyDecision(False, "pii_in_output")
        return PolicyDecision(True, "allowed")
