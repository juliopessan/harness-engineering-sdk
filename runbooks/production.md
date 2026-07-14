# Production runbook

## Ownership

- Service owner:
- On-call channel:
- Business escalation:
- Security escalation:

## Health signals

- Availability/SLO:
- Quality sample rate:
- Policy violation alert:
- Cost alert:
- Data/retrieval freshness alert:

## Triage

1. Identify affected case version and traffic slice.
2. Contain with feature flag, tool denial, model fallback, or kill switch.
3. Preserve sanitized traces and evidence.
4. Classify provider, data, policy, prompt, code, or downstream failure.
5. Roll back when containment does not restore the SLO.

## Recovery verification

- Smoke test passed.
- Critical regression subset passed.
- Queued work reconciled.
- Monitoring stable for the defined observation window.
- Stakeholders notified.

## Post-incident

Create a sanitized regression case, assign corrective actions, update the threat/failure model, and record whether the release gate should change.

