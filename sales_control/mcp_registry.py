"""Manual MCP configuration manifest. No credentials and no live calls."""
from dataclasses import dataclass

@dataclass(frozen=True)
class MCPConnection:
    name: str
    purpose: str
    configured: bool = False
    enabled: bool = False

CONNECTIONS = (
    MCPConnection("crm", "Accounts, contacts, leads, deals and pipeline"),
    MCPConnection("email", "Outbound correspondence and email thread context"),
    MCPConnection("calendar", "Meeting scheduling and follow-ups"),
    MCPConnection("documents", "Quotes, proposals and mutual action plans"),
    MCPConnection("enrichment", "Company and contact enrichment"),
    MCPConnection("meetings", "Meeting notes and transcription"),
    MCPConnection("messaging", "Internal escalation and notifications"),
    MCPConnection("knowledge", "RAG retrieval for company SOPs and product information"),
)

def status():
    return [vars(connection).copy() for connection in CONNECTIONS]
