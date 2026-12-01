"""Deterministic sales agent workflow planning without network side effects."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any

class Status(str, Enum):
    READY = "ready"
    BLOCKED = "blocked"
    NEEDS_APPROVAL = "needs_approval"

class Action(str, Enum):
    QUALIFY_LEAD = "qualify_lead"
    PREPARE_OUTREACH = "prepare_outreach"
    UPDATE_CRM = "update_crm"
    SEND_OUTREACH = "send_outreach"
    PROPOSE_DISCOUNT = "propose_discount"
    GENERATE_PROPOSAL = "generate_proposal"
    CLOSE_DEAL = "close_deal"

@dataclass(frozen=True)
class AgentTask:
    tenant_id: str
    actor_id: str
    action: Action
    record_id: str
    payload: dict[str, Any] = field(default_factory=dict)

@dataclass(frozen=True)
class Decision:
    status: Status
    reasons: tuple[str, ...]
    required_connections: tuple[str, ...]
    approval_required: bool
    trace: dict[str, str]

REQUIRED_CONNECTIONS = {
    Action.QUALIFY_LEAD: ("crm",),
    Action.PREPARE_OUTREACH: ("crm",),
    Action.UPDATE_CRM: ("crm",),
    Action.SEND_OUTREACH: ("crm", "email"),
    Action.PROPOSE_DISCOUNT: ("crm",),
    Action.GENERATE_PROPOSAL: ("crm", "documents"),
    Action.CLOSE_DEAL: ("crm",),
}
HIGH_RISK = {Action.SEND_OUTREACH, Action.PROPOSE_DISCOUNT, Action.CLOSE_DEAL}


def evaluate_task(task: AgentTask, connected: set[str] | None = None,
                  approved: bool = False) -> Decision:
    """Plan only. Approval does not imply execution. Fail closed on missing context."""
    connected = connected or set()
    for name in ("tenant_id", "actor_id", "record_id"):
        if not getattr(task, name).strip():
            raise ValueError(f"{name} is required")
    missing = tuple(c for c in REQUIRED_CONNECTIONS[task.action] if c not in connected)
    needs_approval = task.action in HIGH_RISK
    reasons = []
    if missing:
        reasons.append("Required MCP connections not configured: " + ", ".join(missing))
    if needs_approval and not approved:
        reasons.append("Explicit human approval required before any external execution")
    status = (Status.BLOCKED if missing else
              Status.NEEDS_APPROVAL if needs_approval and not approved else Status.READY)
    return Decision(status, tuple(reasons), missing, needs_approval, {
        "tenant_id": task.tenant_id, "actor_id": task.actor_id,
        "action": task.action.value, "record_id": task.record_id,
        "evaluated_at": datetime.now(timezone.utc).isoformat(),
        "execution_mode": "dry_run",
    })


class SalesControl:
    """No side effects; external connectors must be implemented and enabled separately."""
    def __init__(self, connections: set[str] | None = None):
        self.connections = connections or set()

    def plan(self, task: AgentTask, approved: bool = False) -> Decision:
        return evaluate_task(task, self.connections, approved)
