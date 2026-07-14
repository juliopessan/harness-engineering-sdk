from __future__ import annotations

import json

from harness_sdk import ExecutionContext, Harness, HarnessRequest
from harness_sdk.defaults import InMemoryTelemetry
from harness_sdk.policy import DeterministicPolicy


class MigrationCodeGenerator:
    """Replace with AzureOpenAIModel in a deployed case."""

    def generate(self, request: HarnessRequest) -> str:
        mapping = json.loads(request.content)
        return (
            "def transform(row):\n"
            f"    return {{'{mapping['target']}': row['{mapping['source']}']}}\n\n"
            "def reconcile(source_count, target_count):\n"
            "    return source_count == target_count\n"
        )


mapping = {"source": "customer_name", "target": "customer_full_name"}
telemetry = InMemoryTelemetry()
harness = Harness(
    model=MigrationCodeGenerator(),
    policy=DeterministicPolicy(deny_pii=True),
    telemetry=telemetry,
)
result = harness.run(
    HarnessRequest(
        content=json.dumps(mapping),
        context=ExecutionContext("data-migration-factory", "migration-001"),
    )
)
print(result.output)

