"""Run with python -m sales_control.cli (dry-run only)."""
import argparse
import json
from .core import Action, AgentTask, SalesControl
from .mcp_registry import status


def main():
    parser = argparse.ArgumentParser(description="Sales AI control center (dry-run)")
    parser.add_argument("--connections", action="store_true", help="Show manual MCP connection checklist")
    parser.add_argument("--action", choices=[a.value for a in Action], default="qualify_lead")
    parser.add_argument("--tenant-id", default="demo-tenant")
    parser.add_argument("--actor-id", default="demo-operator")
    parser.add_argument("--record-id", default="demo-lead")
    args = parser.parse_args()
    if args.connections:
        print(json.dumps(status(), indent=2))
        return
    task = AgentTask(args.tenant_id, args.actor_id, Action(args.action), args.record_id)
    decision = SalesControl().plan(task)
    print(json.dumps({
        "status": decision.status.value, "reasons": decision.reasons,
        "required_connections": decision.required_connections,
        "approval_required": decision.approval_required, "trace": decision.trace,
    }, indent=2))

if __name__ == "__main__":
    main()
