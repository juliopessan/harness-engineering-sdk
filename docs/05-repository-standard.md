# Repository standard

```text
docs/                 operating model, architecture, SDLC, governance
src/harness_sdk/      reusable SDK
templates/            reusable case and decision templates
examples/             executable reference cases
tests/                SDK tests and contract tests
evals/                datasets, rubrics, experiment outputs
runbooks/             operational procedures
.github/workflows/    automated gates
```

## Versioning

- SDK follows semantic versioning.
- Prompts, policies, schemas, datasets, and model deployment configuration are immutable release inputs.
- Each deployment produces a manifest containing their versions and evaluation evidence.
- Breaking contract changes require a migration note and major SDK version.

## Promotion rule

Reusable code enters the SDK only after two real use cases demonstrate the same abstraction. Until then, keep it in the application. This “rule of two” protects the SDK from speculative architecture.

