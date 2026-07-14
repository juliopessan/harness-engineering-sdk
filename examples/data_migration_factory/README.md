# Data Migration Factory reference case

This case wraps a mapping-to-code workflow without placing migration business rules inside the SDK.

Flow: validate mapping, generate code, validate required hooks, record telemetry, and evaluate critical slices before release.

```bash
python examples/data_migration_factory/app.py
python examples/data_migration_factory/eval.py
```

