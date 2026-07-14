# AI SDLC

## Lifecycle and gates

| Stage | Required outputs | Exit gate |
|---|---|---|
| 0. Intake | problem statement, owner, users, value hypothesis | accountable sponsor and measurable outcome |
| 1. Discovery | process map, data inventory, baseline, constraints | feasibility and data access confirmed |
| 2. Risk classification | AI impact tier, privacy/security/threat review | controls mapped to risks |
| 3. Architecture | context diagram, ADRs, NFRs, failure modes | architecture review approved |
| 4. Evaluation design | golden set, metrics, thresholds, red-team plan | acceptance contract frozen |
| 5. Build | code, prompts, schemas, tests, telemetry | pull request checks pass |
| 6. Validate | offline eval, integration, security, load, human review | release evidence meets thresholds |
| 7. Release | deployment plan, rollback, model/prompt/config versions | go/no-go approval |
| 8. Operate | dashboards, alerts, incident and feedback loops | SLOs healthy |
| 9. Improve/retire | drift review, backlog, decommission evidence | controlled change or shutdown |

## Delivery increments

- **Slice 0 — Walking skeleton:** one end-to-end happy path with tracing and no production data.
- **Slice 1 — Reliable baseline:** deterministic validation, typed outputs, negative paths, golden dataset.
- **Slice 2 — Production candidate:** security controls, load behavior, cost budgets, rollback.
- **Slice 3 — Controlled scale:** operational dashboards, feedback, drift and optimization loops.

## Definition of ready

A case is ready for implementation when its intended decision/action, human accountability, source data, forbidden behaviors, baseline, target metrics, and rollback boundary are explicit.

## Definition of done

Done means reproducible evaluation evidence, traceable versions, documented failure handling, security/privacy approval appropriate to risk, production telemetry, an owned runbook, and a tested rollback. “The prompt looked good on my laptop” remains scientifically adorable, but insufficient.

## Change classes

| Change | Minimum validation |
|---|---|
| Documentation only | review and link check |
| Deterministic code | unit + integration regression |
| Prompt/config | golden set + slice analysis |
| Model/provider | full evaluation, cost/latency, safety regression |
| Tool permission/data source | threat review + integration + authorization tests |
| High-impact workflow | human validation and formal release approval |

