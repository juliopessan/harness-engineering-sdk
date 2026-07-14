# Vision and operating model

## Purpose

Harness Engineering is the reusable control plane around an AI capability. It makes model behavior observable, testable, governable, replaceable, and safe to operate.

## Product layers

| Layer | Responsibility | Stability |
|---|---|---|
| Case application | Business workflow and domain rules | Changes per project |
| Harness | Context, tools, policy, retries, evaluation hooks | Composable |
| SDK core | Contracts, result types, telemetry events, errors | Highly stable |
| Adapters | Azure/OpenAI, storage, search, observability | Replaceable |
| Platform | CI/CD, secrets, environments, dashboards | Organization-wide |

## Supported case families

1. Agent and multi-agent workflows.
2. RAG and document intelligence.
3. Data migration and code transformation.
4. Hybrid cases composed from the same primitives.

## Non-goals

- Hiding all provider APIs behind a lowest-common-denominator abstraction.
- Embedding business rules in the SDK.
- Treating prompts as the complete application.
- Releasing based only on a successful demo.

## Golden path

Every case begins from a template, implements stable ports, records decisions, defines an evaluation contract before production, and progresses through evidence-based gates.

