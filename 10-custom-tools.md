# `10-custom-tools.py` — Explained

**Source file:** `10-custom-tools.py`  
**Concept:** **Custom tools** let an agent call your own Python functions for real capabilities (time, files, calculations, APIs, etc.).  
**Audience:** Beginners to Python and Agentic AI.

---

## Big picture: who provides what?

| Layer | Provided by | Role |
|---|---|---|
| **Python** | Language + stdlib (`datetime`, file I/O) | Actual tool logic |
| **Agents SDK** | `@function_tool`, `Agent`, `Runner.run` | Exposes Python functions to model as callable tools |
| **Agentic AI** | Model | Decides which tool to call and with what arguments |
| **OpenRouter** | LLM service | Generates tool calls/final answers |

---

## Walkthrough

### 1) Custom tools
```python
@function_tool(name_override="get_datetime", description_override="Get current date and time")
def get_datetime() -> str:
    return f"Current time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
```
- **Python:** gets current time.
- **SDK:** makes it callable by the agent.

```python
@function_tool(name_override="read_session_file", ...)
def read_session_file(session_id: str = "session_01") -> str:
    ... open sessions/{session_id}.txt ...
```
- **Python:** file read, error handling.
- **SDK:** generates tool schema from signature (including default value).

```python
@function_tool(name_override="count_words", ...)
def count_words(text: str) -> int:
    return len(text.split())
```
- **Python:** string splitting/counting.

### 2) Agent with multiple custom tools
```python
agent = Agent(name="CustomToolBot", model="openai/openrouter/free", tools=[get_datetime, read_session_file, count_words], ...)
```
The model can pick the right tool based on user intent.

### 3) Runs
- “What is the current time, and what was my last session about?” → may call `get_datetime` and `read_session_file`.
- “Count the words in...” → may call `count_words`.

---

## Likely trace

| Step | Where | What happens |
|---:|---|---|
| 1 | **SDK** | Sends prompt + schemas for all 3 tools. |
| 2 | **Model** | Chooses tool(s) and arguments. |
| 3 | **SDK/Python** | Executes selected Python function(s). |
| 4 | **SDK/Model** | Model receives tool results and writes final response. |

## Key takeaway

Custom tools are where **real-world capability** comes from. The model provides reasoning and language; Python provides reliable actions (math, files, APIs, DBs). Keep tools small, well-named, and clearly described. Also validate inputs for safety.