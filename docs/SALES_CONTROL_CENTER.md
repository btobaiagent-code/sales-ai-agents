# Sales AI Agent Control Center — implementation draft

## Scope
A non-executing control layer added alongside the existing lead finder, follow-up, CSV outreach, and executive summary scripts. The existing scripts are **not launched, modified, or connected** by this layer. They may still have independent network/send behavior if run directly; do not treat this module as a security wrapper for those scripts.

## Initial workflow
1. Lead discovery and qualification — CRM connection needed.
2. CRM hygiene and opportunity creation — CRM connection needed; write actions should require operator review when implemented.
3. Draft outreach and meeting preparation — CRM, then optional enrichment, knowledge, calendar and meetings.
4. Follow-up and proposal generation — CRM and document connector; external send requires approval.
5. Negotiation and closing — discounts, contract commitments, and close-stage transitions need authorized human approval.
6. Handoff to onboarding and customer success — proposed next integration, not implemented in this patch.

## Manual MCP configuration
Everything is **unconfigured and disabled**. Run `python -m sales_control.cli --connections` for the checklist. Later configure tenant-scoped endpoints and secret references for CRM, email, calendar, documents, enrichment, meetings, messaging and knowledge. Credentials should be placed in a secret manager/environment, never in Git. Do not add actual connection parameters until the operator supplies them.

## Control contract
- Every task includes tenant_id, actor_id, action and record_id.
- Missing dependencies block execution. High-risk actions additionally require human approval.
- This is a planning-only dry-run module; it never writes CRM records, sends email, updates prices or commits deals.
- Real execution implementation must independently enforce tenant isolation, per-tool RBAC, scopes, approval identities, expiration, immutable audit events, idempotency, retries, rate limits and suppression/opt-out compliance.
- Explicit review is needed before enabling any existing legacy script on real contacts.

## Dashboard contract (proposed, not validated targets)
| Workflow | Dashboard KPI | Suggested target |
|---|---|---|
| Lead qualification | Lead qualification completeness | >= 95% |
| CRM operations | Required CRM fields filled | >= 98% |
| Outreach | Human-approved outbound messages | 100% |
| Pipeline | Deals with next step and owner | >= 95% |
| Customer handoff | Handoffs with complete packet | >= 95% |
| Governance | Unauthorized commercial actions | 0 |

Indicators: pending approvals, blocked dependencies, connection health, task age, audit coverage, lead-to-meeting conversion, stage movement, follow-up overdue, and SOP exceptions. Targets must be confirmed by business owners before production use.

## Escalation rules (proposed)
- Missing connection: stop task and notify operations owner; do not retry endlessly.
- Missing/ambiguous data: queue for CRM owner correction before outbound action.
- Price discounts, legal terms or contract signature: queue to designated authorized approver; no autonomous approval.
- Duplicate lead or potential opt-out: suppress outbound and request human review.
- SLA breach: flag to manager; no automatic financial or customer-impacting action.

## Rollout
P0: implement manual connection management and actual approval/audit persistence; tenant isolation; secret storage.
P1: read-only CRM ingestion and qualification with deterministic evaluation tests.
P2: draft-only outreach and CRM updates via review queue with opt-out safeguards.
P3: proposals, handoffs, KPI dashboards and staged integrations.
P4: production evaluation, monitoring, load testing, incident procedures and rollout gates.

## Smoke test
`python -m unittest discover -s tests -p 'test_sales_control.py' -v`

The values in the table are proposed operational targets, not historical measured performance.
