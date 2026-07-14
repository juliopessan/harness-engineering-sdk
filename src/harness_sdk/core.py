"""Stable, provider-neutral contracts used by applications and adapters."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field
from enum import StrEnum
from typing import Any, Protocol


class HarnessError(StrEnum):
    POLICY_DENIED = "policy_denied"
    PROVIDER_FAILURE = "provider_failure"
    INVALID_OUTPUT = "invalid_output"
    TIMEOUT = "timeout"
    INTERNAL = "internal"


@dataclass(frozen=True, slots=True)
class ExecutionContext:
    case_id: str
    correlation_id: str
    user_id: str | None = None
    metadata: Mapping[str, str] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class HarnessRequest:
    content: str
    context: ExecutionContext
    parameters: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class HarnessResult:
    success: bool
    output: str | None = None
    error: HarnessError | None = None
    metadata: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class PolicyDecision:
    allowed: bool
    reason: str


class ModelPort(Protocol):
    def generate(self, request: HarnessRequest) -> str: ...


class PolicyPort(Protocol):
    def evaluate_input(self, request: HarnessRequest) -> PolicyDecision: ...

    def evaluate_output(self, request: HarnessRequest, output: str) -> PolicyDecision: ...


class TelemetryPort(Protocol):
    def emit(self, event: str, attributes: Mapping[str, Any]) -> None: ...

