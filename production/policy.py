from dataclasses import dataclass
@dataclass(frozen=True)
class Context:
    tenant_id: str
    user_id: str
    role: str

READ_ACTIONS = frozenset({"search_leads","read_catalog","read_crm"})
APPROVAL_ACTIONS = frozenset({"send_message","make_call","quote","discount","close_order","update_crm"})

def authorize(ctx: Context, resource_tenant: str, action: str) -> str:
    """Planning policy only; context must come from verified server-side identity."""
    if not ctx.tenant_id or not ctx.user_id or ctx.tenant_id != resource_tenant:
        return "deny"
    if ctx.role not in {"admin","operator","viewer"}:
        return "deny"
    if action in READ_ACTIONS:
        return "allow_read"
    if action in APPROVAL_ACTIONS and ctx.role in {"admin","operator"}:
        return "require_approval"
    return "deny"
