# Hybrid marketplace MVP
Inspired by public AgentsAt workflows, not a private API integration.
Run from repository root: python -m marketplace.demo
Tests: python -m unittest marketplace.test_engine -v
Matching requires same authorized tenant, active verified profile, matching industry and territory. Experience breaks ranking ties via bounded score. Verification flags in demo are synthetic. Commission preview uses collected eligible revenue, not order value, and never pays money.
Next: authenticated profile onboarding, opportunity applications, database-backed verification and consent, assignment approval, agreement versions, commission ledger and disputes, LangGraph/MCP tool adapters, UI and integration tests. Cross-company marketplace discovery requires explicit publication and sharing policies; current matcher is tenant-local. No external calls, scraping, real identity checks or payouts.
