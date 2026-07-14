# Harness Engineering SDK

Reusable AI delivery system for production-grade agents, RAG, document intelligence, and data-migration workloads.

The repository combines:

- a small Python SDK with stable contracts and provider adapters;
- composable runtime harnesses;
- an AI-specific SDLC with evidence-based quality gates;
- project templates, ADRs, risk controls, evaluation datasets, and runbooks;
- CI checks that prevent unsafe or unevaluated releases.

## Start here

1. Read [`docs/00-vision.md`](docs/00-vision.md).
2. Select a case template in [`templates/cases`](templates/cases).
3. Complete the intake and architecture documents.
4. Implement against the contracts in `src/harness_sdk`.
5. Run `make verify` and attach the resulting evidence to the release decision.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
pytest
python examples/minimal_agent.py
```

Create a new case:

```bash
harness new "Customer Email Agent" --type agent
harness new "Migration Factory" --type data-migration
```

## v0.2 capabilities

- Pydantic configuration with fail-fast validation.
- Azure OpenAI adapter using an optional dependency.
- OpenTelemetry event sink for Application Insights-compatible pipelines.
- Deterministic PII and tool allowlist policy.
- Evaluation gates by critical business slice.
- CLI-based case scaffolding.
- Data Migration Factory reference implementation.

## v0.3 capabilities

- Async harness with bounded retries and circuit breaker.
- Immutable, content-addressed prompt registry.
- Azure OpenAI Managed Identity factory.
- Azure AI Search adapter using Managed Identity by default.
- Machine-readable release evidence.
- Multi-agent Data Migration Factory reference pipeline.

## Design principle

The SDK standardizes boundaries, telemetry, policy enforcement, evaluation, and failure behavior. Business workflows remain ordinary application code. This keeps the platform reusable without turning every project into a hostage of the framework.
