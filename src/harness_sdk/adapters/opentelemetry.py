"""OpenTelemetry telemetry adapter with lazy optional imports."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any


@dataclass(slots=True)
class OpenTelemetrySink:
    tracer_name: str = "harness_sdk"

    def emit(self, event: str, attributes: Mapping[str, Any]) -> None:
        try:
            from opentelemetry import trace
        except ImportError as exc:
            raise RuntimeError("Install harness-engineering-sdk[observability]") from exc
        span = trace.get_current_span()
        span.add_event(event, attributes={key: str(value) for key, value in attributes.items()})
