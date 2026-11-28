# `11-mcp.py` — Explained

**Source file:** `11-mcp.py`  
**Concept:** **MCP (Model Context Protocol)** — connect agents to external tool servers through a standard protocol.  
**Audience:** Beginners to Python and Agentic AI.

---

## Big picture: who provides what?

| Layer | Provided by | Role |
|---|---|---|
| **Python** | Language/async | Script setup and run |
| **Agents SDK** | `HostedMCPTool` (available in SDK), `Agent`, `Runner` | MCP integration point |
| **MCP server** | External process/service | Hosts tools/data outside your Python process |
| **Agentic AI** | Model | Decides when to use MCP-provided tools |
| **OpenRouter** | LLM service | Model responses |

---

## What this file shows

The file is mostly **educational/demo scaffolding**. It explains MCP and shows where `HostedMCPTool` would be configured, but the actual MCP tool is commented out:

```python
# mcp_file_search = HostedMCPTool(
#     name="search_files",
#     description="Search for files in the workspace",
#     server="file-search",
# )
```

The agent created has no MCP tools attached; it only has instructions describing MCP. So when run, it gives an explanation — it doesn’t actually call an MCP server.

## MCP concept in plain language

- **Normal function tool:** Python function runs inside your app.
- **MCP tool:** tool runs on a separate MCP server (local or remote). The agent talks to it through a standard protocol.
- **Why useful:** reuse tools across apps/agents, isolate capabilities, connect systems like files, GitHub, databases, browsers.

## Likely real trace (if MCP tool configured)

| Step | Where | What happens |
|---:|---|---|
| 1 | **SDK** | Sends prompt + MCP tool definitions to model. |
| 2 | **Model** | Chooses MCP tool (e.g. `search_files`). |
| 3 | **SDK/MCP** | SDK sends tool call to MCP server. |
| 4 | **MCP server** | Executes tool and returns result. |
| 5 | **Model** | Uses result to answer user. |

## Key takeaway

MCP standardizes how agents access external tools. In this repo, `11-mcp.py` is a concept demo; to make it real, you need a running MCP server and a properly configured `HostedMCPTool` (or SDK-supported MCP connection) added to the agent.