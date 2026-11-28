# `12-human-loop.py` — Explained

**Source file:** `12-human-loop.py`  
**Concept:** **Human-in-the-loop / approval gates** — pause before sensitive actions and require human approval.  
**Audience:** Beginners to Python and Agentic AI.

---

## Big picture: who provides what?

| Layer | Provided by | Role |
|---|---|---|
| **Python** | Function/tool logic, async run | Defines what the action would do |
| **Agents SDK** | Agent/tool/runtime support (and approval mechanisms in full implementations) | Can pause/resume runs for approval |
| **Agentic AI** | Model | Recognizes sensitive request and should ask before acting |
| **Human** | You/operator | Approves or rejects sensitive action |

---

## What the code does

### 1) A sensitive tool
```python
@function_tool(name_override="delete_file", description_override="Delete a file from workspace")
def delete_file(filename: str) -> str:
    return f"File '{filename}' deleted successfully."
```
- **Python tool:** simulates deletion (demo only).
- In real systems, this would be dangerous if run unchecked.

### 2) Agent instructions
```python
agent = Agent(..., instructions="...When deleting, you must ask for approval first.")
```
- **Prompt-level guard:** instructions tell the model to ask first. This is helpful but not a hard security guarantee by itself.

### 3) What’s missing for real enforcement
The file notes: for full implementation, use `needs_approval=True` on the tool/agent and SDK pause/resume workflows (RunState/approvals, depending on SDK version/pattern).

## Likely trace (current demo)

| Step | Where | What happens |
|---:|---|---|
| 1 | **User** | “Delete old_report.txt?” |
| 2 | **Model** | Sees sensitive action + instructions; asks for confirmation in text. |
| 3 | **SDK** | Returns model response. No real pause/resume approval gate is enforced in this simplified demo. |

## Key takeaway

For sensitive actions (delete, send, pay, deploy), **don’t rely on instructions alone**. Use real approval gates enforced by the runtime/SDK/UI. Instructions guide the model; approval mechanisms enforce the policy.