# `13-sandbox.py` — Explained

**Source file:** `13-sandbox.py`  
**Concept:** **Sandboxing** — limit what an agent can access by giving it restricted tools and a controlled workspace.  
**Audience:** Beginners to Python and Agentic AI.

---

## Big picture: who provides what?

| Layer | Provided by | Role |
|---|---|---|
| **Python** | File I/O, `os.listdir`, try/except | Implements tool behavior |
| **Agents SDK** | `@function_tool`, `Agent`, `Runner.run` | Exposes tools to model; runs agent loop |
| **Agentic AI** | Model | Decides which allowed tool to use |
| **Security design** | You/app architecture | Defines boundaries (what’s allowed/denied) |

---

## Walkthrough

### 1) Sandbox-aware tools
```python
@function_tool(name_override="read_workspace_file", ...)
def read_workspace_file(filepath: str) -> str:
    with open(filepath, "r") as f:
        return f.read()[:200]...
```
- **Python:** reads file.
- **Sandbox intent:** only workspace files should be accessible. In this demo, the code does not fully enforce path restrictions — a real sandbox should validate/normalize paths and block escapes like `../`.

```python
@function_tool(name_override="list_workspace", ...)
def list_workspace(path: str = ".") -> str:
    items = os.listdir(path)[:10]
    return ...
```
Lists directory contents (limited to 10 items in demo).

### 2) Agent instructions
```python
Agent(..., instructions="You work inside an isolated sandbox workspace... cannot access anything outside your sandbox.")
```
- **Instructions** guide the model, but **real security** must be enforced by tool/runtime boundaries, not just prompts.

### 3) Run
The agent is asked to list workspace and read `session_01.txt`.

## Likely trace

| Step | Where | What happens |
|---:|---|---|
| 1 | **Model** | Decides to call `list_workspace` and/or `read_workspace_file`. |
| 2 | **SDK/Python** | Executes those tools, returns file list/content. |
| 3 | **Model** | Summarizes findings. |

## Key takeaway

Sandboxing is a **security pattern**: give the agent only the tools and data it needs. Instructions help, but enforcement belongs in code/runtime (path allowlists, permissions, isolated containers/workspaces). This file demonstrates the concept; production sandboxes need stronger technical controls.