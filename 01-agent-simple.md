# `01-agent-simple.py` — Explained

**Source file:** `01-agent-simple.py`  
**Concept:** A simple **tool-using agent** — the agent can call a Python function (`add`) when it needs to do math.  
**Audience:** Beginners to Python and Agentic AI.

---

## Big picture: who provides what?

| Layer | Provided by | Role in this file |
|---|---|---|
| **Python language** | Python itself | Functions, decorators, type hints, `async/await`, imports, `if`, `print` |
| **Python standard library** | `asyncio`, `os` | Run async code, read environment variables |
| **3rd-party packages** | `python-dotenv`, `openai` | Load `.env`; OpenAI-compatible async API client |
| **OpenAI Agents SDK** | `agents` package | `Agent`, `@function_tool`, `Runner.run`, `set_default_openai_client`, `set_tracing_disabled` |
| **Agentic AI concept** | Model + SDK | Model decides to call the `add` tool, SDK executes it, model gives final answer |
| **External service** | OpenRouter | Hosts the LLM (`openai/openrouter/free`) |

---

## Code walkthrough

### 1) Setup and imports
```python
from agents import Agent, function_tool, Runner
from agents import set_default_openai_client, set_tracing_disabled
from openai import AsyncOpenAI
import asyncio, os
```
- **Python:** `import` brings modules into the file.
- **Agents SDK:** provides agent building blocks and runtime.
- **openai package:** talks to OpenAI-compatible APIs.
- **stdlib:** `asyncio` for async execution, `os` for environment variables.

The `try/except` around `load_dotenv()` loads `.env` if `python-dotenv` is installed; otherwise continues.

### 2) API key and client configuration
```python
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
if not OPENROUTER_API_KEY: raise ValueError("OPENROUTER_API_KEY missing")

set_default_openai_client(AsyncOpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=OPENROUTER_API_KEY,
    default_headers={"HTTP-Referer":"https://github.com/rahul/MyAgenticLab","X-OpenRouter-Title":"MyAgenticLab"},
))
set_tracing_disabled(True)
```
- **Python/stdlib:** reads env var and raises a clear error if missing.
- **OpenAI client:** `AsyncOpenAI(...)` points to OpenRouter.
- **Agents SDK:** `set_default_openai_client(...)` makes this client the default; `set_tracing_disabled(True)` avoids tracing warnings when OpenAI tracing isn’t configured.

### 3) Define a tool
```python
@function_tool(name_override="add", description_override="Add two integers")
def add(a: int, b: int) -> int:
    """Adds two integers."""
    return a + b
```
- **Python:** normal function with type hints; returns `a + b`.
- **Agents SDK decorator `@function_tool`:** wraps the function as a tool the agent can call. The name/description help the model understand when to use it.
- **Agentic concept:** the model doesn’t do Python math by itself reliably; it can *request* this tool, and the SDK runs the real Python code.

### 4) Create the agent
```python
agent = Agent(
    name="ToolBot",
    model="openai/openrouter/free",
    tools=[add],
    instructions="You are a math assistant. Use the add tool when asked to calculate.",
)
```
- **SDK:** `Agent` bundles name, model, tools, and instructions.
- **Agentic concept:** instructions steer behavior; tools give capabilities.

### 5) Run it
```python
async def main():
    result = await Runner.run(agent, "What is 3 plus 5?")
    print("Agent result:", result.final_output)

if __name__ == "__main__":
    asyncio.run(main())
```
- **Python:** async entrypoint with `asyncio.run(main())`.
- **SDK:** `Runner.run(...)` sends the prompt to the model, handles tool calls if requested, returns the final result.

---

## Likely step-by-step trace

Prompt: `"What is 3 plus 5?"`

| Step | Where | What happens |
|---:|---|---|
| 1 | **Python** | Program starts, loads env, configures client, defines tool/agent. |
| 2 | **SDK** | `Runner.run` sends user message + tool schema for `add(a:int,b:int)` to the model. |
| 3 | **Model (agentic decision)** | Recognizes a math request and chooses the `add` tool with `a=3, b=5`. |
| 4 | **SDK** | Executes the Python `add(3,5)` locally. |
| 5 | **Python tool** | Returns `8`. |
| 6 | **SDK/Model** | Tool result is sent back; model responds with final text like “3 plus 5 is 8”. |
| 7 | **Python** | Prints `result.final_output`. |

## Key takeaway

This is the smallest useful pattern for agentic AI: **LLM + tool + loop**. Python provides the real function; the SDK provides the tool wrapper and runtime; the model decides when to call the tool.