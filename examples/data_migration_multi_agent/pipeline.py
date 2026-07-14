from __future__ import annotations

import asyncio
from dataclasses import dataclass
from pathlib import Path

from harness_sdk import AsyncHarness, ExecutionContext, HarnessRequest
from harness_sdk.defaults import AllowAllPolicy, InMemoryTelemetry
from harness_sdk.evidence import ReleaseEvidence
from harness_sdk.prompts import PromptRegistry


@dataclass(slots=True)
class SpecialistModel:
    name: str

    async def generate(self, request: HarnessRequest) -> str:
        await asyncio.sleep(0)
        return f"[{self.name}:approved] {request.content}"


async def main() -> None:
    root = Path(__file__).parent
    registry = PromptRegistry(root / "prompts")
    telemetry = InMemoryTelemetry()
    artifact = "customers: legacy.customer_name -> gold.customer_full_name"

    for stage in ("discover", "map", "generate", "validate", "reconcile"):
        prompt = registry.get(stage, "1.0.0")
        harness = AsyncHarness(SpecialistModel(stage), AllowAllPolicy(), telemetry)
        result = await harness.run(
            HarnessRequest(
                prompt.render(input=artifact),
                ExecutionContext("data-migration-multi-agent", f"run-001:{stage}"),
            )
        )
        if not result.success or result.output is None:
            raise RuntimeError(f"stage failed: {stage}")
        artifact = result.output

    evidence = ReleaseEvidence.create(
        case_id="data-migration-multi-agent",
        release_version="0.1.0",
        commit="local-example",
        sdk_version="0.3.0",
        evaluation_passed=True,
        evaluation_score=1.0,
        quality_gates={"lint": True, "types": True, "tests": True, "reconciliation": True},
        components={"prompt_set": "1.0.0", "model": "local-specialist"},
    )
    evidence.write(root / "release-evidence.json")
    print(artifact)
    print(f"releasable={evidence.is_releasable()}")


if __name__ == "__main__":
    asyncio.run(main())

