from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
@dataclass(frozen=True)
class Agent:
    id: str
    tenant: str
    industries: tuple[str,...]
    territories: tuple[str,...]
    years: int
    verified: bool = False
    active: bool = True
@dataclass(frozen=True)
class Opportunity:
    id: str
    tenant: str
    industry: str
    territory: str

def match(tenant: str, opportunity: Opportunity, agents: list[Agent]):
    if not tenant or opportunity.tenant != tenant:
        raise PermissionError("Tenant mismatch")
    results=[]
    for a in agents:
        if a.tenant != tenant or not a.verified or not a.active:
            continue
        if opportunity.industry.casefold() not in {x.casefold() for x in a.industries}:
            continue
        if opportunity.territory.casefold() not in {x.casefold() for x in a.territories}:
            continue
        score=80+min(20,max(0,a.years)*2)
        results.append({"agent_id":a.id,"score":score,"reasons":["industry match","territory match","verified profile"],"assignment_status":"proposed"})
    return sorted(results,key=lambda x:(-x["score"],x["agent_id"]))

def commission_preview(collected: Decimal, rate: Decimal):
    if not collected.is_finite() or not rate.is_finite() or collected < 0 or not 0 <= rate <= 100:
        raise ValueError("Invalid commission inputs")
    return {"amount":str((collected*rate/100).quantize(Decimal("0.01"),rounding=ROUND_HALF_UP)),"currency":"INR","status":"requires_approval"}
