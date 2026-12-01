# Production foundation
This is a review-only increment, not a production release. Apply migrations to a disposable Supabase project first. Configure Supabase Auth and create organizations/memberships through a trusted administrator. Never expose service-role credentials to browsers. The current preview remains separate.
## Release gates
1. Verify authentication, tenant RLS and cross-tenant denial with two test tenants.
2. Add FastAPI JWT verification and tenant-scoped transactions; no service-role bypass for user requests.
3. Integrate LangGraph with durable checkpoints, bounded tool calls and explicit approvals.
4. Add provider webhooks with signature verification, consent, idempotency and queues.
5. Add Qdrant tenant filters, monitoring, backup restore drills, rate limits and cost budgets.
6. Run integration, security, load and AI evaluation suites before staging and production promotion.
No customer data or live outbound operations until these gates pass.
