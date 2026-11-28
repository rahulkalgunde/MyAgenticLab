# `09-memory.py` — Explained

**Source file:** `09-memory.py`  
**Concept:** **Memory / session context** — keep conversation state across turns and save it to files.  
**Audience:** Beginners to Python and Agentic AI.

---

## Big picture: who provides what?

| Layer | Provided by | Role |
|---|---|---|
| **Python** | `class`, dict/list, file I/O, `datetime`, `asyncio` | Implements a simple session store |
| **dotenv/openai** | 3rd-party | Env and LLM client setup |
| **Agents SDK** | `Agent`, `Runner.run` | Runs the model for each turn |
| **Agentic AI concept** | Memory/context management | Agent appears to “remember” prior conversation |
| **Filesystem** | OS/Python | Persists session text in `sessions/` |

---

## Walkthrough

### 1) `SessionContext` class (pure Python)
```python
class SessionContext:
    def __init__(self, session_id="session_01"):
        self.history = []
    def add_turn(self, user_input, agent_output):
        self.history.append({"user": user_input, "agent": agent_output})
    def save(self): ...  # writes to sessions/session_01.txt
    def load(self): ...  # reads previous file
```
- **Python:** data structure + file read/write. No LLM involved.
- Stores user/agent turns and writes them to a file. **Never store API keys in session files.**

### 2) Agent
```python
agent = Agent(
    name="MemoryBot",
    model="openai/openrouter/free",
    instructions="...Remember the user's name..."
)
```
- **SDK:** defines model behavior.
- **Important:** in this simple example, memory is not automatically injected into every `Runner.run` call as structured chat history. The script demonstrates the *idea* of saving/loading context; true persistent memory depends on how you pass history/messages/sessions into the SDK.

### 3) Three turns
The script runs 3 separate `Runner.run` calls, records outputs in `SessionContext`, and saves to file.

---

## Likely trace

| Step | Where | What happens |
|---:|---|---|
| 1 | **Python** | `SessionContext` loads/saves local session file. |
| 2 | **SDK/Model** | Each `Runner.run` gets the current user message and agent instructions. |
| 3 | **Python** | Script appends turn to `session.history`. |
| 4 | **Python** | `session.save()` writes recent turns to `sessions/session_01.txt`. |

## Key takeaway

**Memory has two parts:** storing state (Python/app logic) and making that state available to the model (SDK/prompt/context design). This file shows a simple manual session log; production memory usually uses SDK session/history mechanisms or explicit context injection. Also: persist conversation data, never secrets.