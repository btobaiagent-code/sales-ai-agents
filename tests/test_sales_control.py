import unittest
from sales_control.core import Action, AgentTask, SalesControl, Status
from sales_control.mcp_registry import CONNECTIONS

class TestSalesControl(unittest.TestCase):
    def task(self, action):
        return AgentTask("tenant-1", "operator-1", action, "record-1")

    def test_all_mcp_connections_are_disabled_by_default(self):
        self.assertTrue(CONNECTIONS)
        self.assertTrue(all(not c.configured and not c.enabled for c in CONNECTIONS))

    def test_missing_crm_blocks_lead_qualification(self):
        decision = SalesControl().plan(self.task(Action.QUALIFY_LEAD))
        self.assertEqual(decision.status, Status.BLOCKED)
        self.assertEqual(decision.required_connections, ("crm",))

    def test_connected_read_only_task_is_ready_to_plan(self):
        decision = SalesControl({"crm"}).plan(self.task(Action.QUALIFY_LEAD))
        self.assertEqual(decision.status, Status.READY)
        self.assertEqual(decision.trace["execution_mode"], "dry_run")

    def test_outreach_requires_explicit_approval(self):
        decision = SalesControl({"crm", "email"}).plan(self.task(Action.SEND_OUTREACH))
        self.assertEqual(decision.status, Status.NEEDS_APPROVAL)
        self.assertTrue(decision.approval_required)

    def test_approval_does_not_bypass_missing_connection(self):
        decision = SalesControl().plan(self.task(Action.CLOSE_DEAL), approved=True)
        self.assertEqual(decision.status, Status.BLOCKED)

    def test_tenant_context_required(self):
        with self.assertRaises(ValueError):
            SalesControl().plan(AgentTask("", "actor", Action.QUALIFY_LEAD, "lead"))

if __name__ == "__main__":
    unittest.main()
