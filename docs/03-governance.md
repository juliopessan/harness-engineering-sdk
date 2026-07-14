# Governance and assurance

## Risk tiers

| Tier | Example | Required posture |
|---|---|---|
| T0 | internal drafting, no sensitive data | standard engineering controls |
| T1 | business assistance with human review | evaluation, privacy, audit trail |
| T2 | recommendation affecting customers/operations | independent validation, explicit human authority, enhanced monitoring |
| T3 | regulated or consequential automated action | specialist legal/risk review; automation may be prohibited |

## Mandatory controls

- Least-privilege identity for every tool and data source.
- Secrets outside prompts, code, logs, and evaluation fixtures.
- Content/data classification and retention policy.
- Input, output, and tool-call policy decisions recorded.
- Model, prompt, retrieval index, tool, and configuration versions traceable.
- Human escalation for ambiguity, low confidence, policy failure, or downstream outage.
- Kill switch and tested rollback for production changes.

## Release authority

The product owner accepts business behavior; engineering accepts reliability; security/privacy accepts relevant controls; the named operational owner accepts supportability. Approval is proportional to the risk tier.

