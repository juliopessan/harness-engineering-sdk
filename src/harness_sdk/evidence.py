"""Machine-readable release evidence generation."""

from __future__ import annotations

import json
import platform
from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any


@dataclass(frozen=True, slots=True)
class ReleaseEvidence:
    case_id: str
    release_version: str
    commit: str
    sdk_version: str
    evaluation_passed: bool
    evaluation_score: float
    quality_gates: dict[str, bool]
    components: dict[str, str]
    generated_at: str
    runtime: str

    @classmethod
    def create(
        cls,
        case_id: str,
        release_version: str,
        commit: str,
        sdk_version: str,
        evaluation_passed: bool,
        evaluation_score: float,
        quality_gates: dict[str, bool],
        components: dict[str, str],
    ) -> ReleaseEvidence:
        return cls(
            case_id=case_id,
            release_version=release_version,
            commit=commit,
            sdk_version=sdk_version,
            evaluation_passed=evaluation_passed,
            evaluation_score=evaluation_score,
            quality_gates=quality_gates,
            components=components,
            generated_at=datetime.now(UTC).isoformat(),
            runtime=platform.python_version(),
        )

    def write(self, path: str | Path) -> Path:
        target = Path(path)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(asdict(self), indent=2, sort_keys=True), encoding="utf-8")
        return target

    def is_releasable(self) -> bool:
        return self.evaluation_passed and all(self.quality_gates.values())

    def as_dict(self) -> dict[str, Any]:
        return asdict(self)

