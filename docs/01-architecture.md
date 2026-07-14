# Reference architecture

```mermaid
flowchart TB
    APP["Case Application"] --> H["Composable Harness"]
    H --> CORE["SDK Core Contracts"]
    H --> POL["Policy and Guardrails"]
    H --> EVAL["Evaluation and Telemetry"]
    CORE --> ADP["Provider Adapters"]
    ADP --> MS["Azure / Microsoft Services"]
    ADP --> ALT["Alternative Providers"]
```

## SDK modules

| Module | Owns | Must not own |
|---|---|---|
| `core` | requests, results, protocols, errors | vendor clients |
| `runtime` | orchestration and lifecycle hooks | domain decisions |
| `policy` | input/output/tool decisions | UI or transport |
| `evaluation` | cases, scorers, thresholds | production routing |
| `adapters` | provider-specific integration | canonical business types |
| `telemetry` | structured events and sinks | secrets or raw sensitive data |

## Dependency rule

Dependencies point inward. The core never imports an adapter. Applications select adapters through dependency injection. Provider-native features may be exposed through explicit capability interfaces rather than leaking through every contract.

## Extension strategy

Prefer a new protocol plus adapter when behavior is broadly reusable. Prefer application code when behavior is case-specific. Promote code into the SDK only after it has proven useful in at least two cases.

