# Data Migration Multi-Agent pipeline

Reference pipeline for discover → map → generate → validate → reconcile. Each specialist has a narrow contract; the pipeline stops at the first failed gate and emits release evidence only after evaluation.

```bash
python examples/data_migration_multi_agent/pipeline.py
```

Production substitution points:

- Replace `SpecialistModel` with `AzureOpenAIModel` or an async provider adapter.
- Store prompts in an immutable artifact registry.
- Replace in-memory telemetry with OpenTelemetry.
- Connect validation and reconciliation to isolated execution infrastructure.

