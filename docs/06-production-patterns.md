# Production patterns

## Async and resilience

Use `AsyncHarness` for network-bound models and tools. Retries apply only to classified transient failures and consume a bounded budget. The circuit breaker prevents repeated calls to an unhealthy dependency. Do not retry policy denials, invalid business input, or permanent authorization errors.

## Prompt supply chain

Prompts are immutable versioned artifacts addressed by name and semantic version. Every release records prompt version and content digest. Changes run the same evaluation gates as model changes.

## Azure identity

Prefer Managed Identity through `DefaultAzureCredential` in Azure environments. API-key support exists for constrained local development but secrets must never enter source, prompts, telemetry, or release evidence.

## Retrieval

Azure AI Search filters must enforce source authorization before documents enter model context. Retrieval telemetry should record index version, result identifiers, latency, and scores without copying sensitive content into logs.

## Release evidence

Each candidate produces a machine-readable evidence file containing component versions, commit, evaluation outcome, quality gates, and runtime. Deployment automation must reject candidates when `is_releasable()` is false.

