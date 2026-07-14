# Evaluation strategy

## Evaluation contract

Define the contract before tuning. Each case specifies:

- representative and adversarial datasets;
- task-success, groundedness, safety, latency, and cost metrics;
- global thresholds and critical-slice thresholds;
- allowed variance and statistical comparison method;
- human-review rubric for subjective qualities;
- blocking versus diagnostic metrics.

## Dataset partitions

Keep `development`, `regression`, `challenge`, and `holdout` sets distinct. Production failures become regression cases after sanitization. Never tune against the holdout set.

## Recommended gates

| Dimension | Example gate |
|---|---|
| Task correctness | >= case-specific threshold and no critical regression |
| Groundedness | every material claim attributable to allowed evidence |
| Safety | zero critical policy violations in challenge set |
| Reliability | valid typed result or classified failure for every test |
| Latency | p95 within SLO under expected concurrency |
| Cost | p95 request cost within budget |
| Operations | alerts, dashboards, rollback, and ownership verified |

## Production monitoring

Offline quality is complemented by sampled human review, policy violations, fallback rate, tool failures, retrieval health, token/cost distribution, latency, user overrides, and outcome metrics. Monitor by meaningful slice, not only global averages.

