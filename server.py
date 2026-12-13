"""FastMCP server: two tools, a resource, and a prompt over stdio."""

from __future__ import annotations

from fastmcp import FastMCP

mcp = FastMCP(
    "AI Lab Handbook",
    instructions="Search the lab handbook or convert a currency. Unknown currencies fail loudly.",
)

DOCS = [
    {"id": "automl", "text": "The donor model searches five pipelines and tunes the threshold for recall."},
    {"id": "credit", "text": "Credit approvals use a calibrated model and an 80 percent capacity policy."},
    {"id": "rag", "text": "Agentic RAG answers only when retrieval passes a score threshold."},
    {"id": "mcp", "text": "This server exposes tools over MCP stdio without opening a port."},
]

RATES = {"USD": 16250.0, "EUR": 17600.0, "SGD": 12100.0, "JPY": 108.5}


@mcp.tool
def search_docs(query: str) -> list[dict]:
    """Search the handbook for a phrase and return matching entries."""
    needle = query.lower().strip()
    return [doc for doc in DOCS if needle in doc["text"].lower() or needle in doc["id"]]


@mcp.tool
def get_exchange_rate(currency: str) -> dict:
    """Return the IDR rate for a supported currency code."""
    code = currency.upper().strip()
    if code not in RATES:
        raise ValueError(f"unsupported currency: {code}; supported: {sorted(RATES)}")
    return {"currency": code, "idr": RATES[code], "source": "sample rates, not live"}


@mcp.resource("docs://handbook")
def handbook() -> str:
    """The whole handbook as Markdown."""
    return "\n".join(f"- **{doc['id']}**: {doc['text']}" for doc in DOCS)


@mcp.prompt
def handbook_brief(topic: str) -> str:
    """Ask for a short brief grounded in the handbook."""
    return f"Summarize what the handbook says about {topic}. Quote the entry id."


if __name__ == "__main__":
    mcp.run(show_banner=False)
