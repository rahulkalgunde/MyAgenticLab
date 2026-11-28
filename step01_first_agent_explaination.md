# `step01_first_agent.py` — Explained

**Source file:** `step01_first_agent.py`  
**Purpose:** Beginner-friendly explanation of the code, with a clear split between **Python**, **installed libraries (OpenAI client / Agents SDK / dotenv)**, and **agentic AI concepts**. Also includes a step-by-step runtime trace.

---

## Big picture: who provides what?

| Layer | Provided by | Role in this file |
|---|---|---|
| **Python language** | Python itself | Syntax: functions, classes, decorators (`@...`), `if`, `try/except`, strings, type hints, `async/await` |
| **Python standard library** | Ships with Python (`asyncio`, `os`) | Run async code, read environment variables |
| **3rd-party Python packages** | Installed via pip (`python-dotenv`, `openai`) | Load `.env`; HTTP client that talks to an OpenAI-compatible API |
| **OpenAI Agents SDK** | `agents` package | `Agent`, `Runner`, `@function_tool`, `set_default_openai_client` — the agent framework |
| **Agentic AI concepts** | Ideas implemented by the SDK + model | Tool use, reasoning loop, instructions, model choosing actions |
| **External service** | OpenRouter (API) | Hosts/routes the actual LLM (`openai/openrouter/free`) that “thinks” |

**Rule of thumb:** Python runs your program. The SDK orchestrates the agent. The model decides what to do.

---

## Code walkthrough

### 1) Docstring (lines 1–8) — *Python*
```python
"""
OpenRouter Agent — All-in-one OpenAI Agents SDK tutorial
...
"""
```
A triple-quoted string at the top of a file is a **module docstring**. Pure Python; used for documentation (tools like `help()` can show it). It doesn’t execute logic.

### 2) Imports (lines 10–14) — *Python syntax, different sources*
```python
from agents import Agent, function_tool, Runner
from agents import set_default_openai_client
from openai import AsyncOpenAI
import asyncio
import os
```
- `from X import Y` / `import X` — **Python** import syntax.
- `agents` → **OpenAI Agents SDK** package.
- `openai` → **OpenAI Python client library** (separate package) that makes HTTP requests to OpenAI-style APIs.
- `asyncio`, `os` → **Python standard library** (built in).

### 3) Loading secrets from `.env` (lines 16–25) — *mostly Python + dotenv*
```python
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
if OPENROUTER_API_KEY is None:
    raise ValueError("OPENROUTER_API_KEY not found. Check your .env file.")
```
| Piece | Who provides it | What it does |
|---|---|---|
| `try` / `except ImportError` / `pass` | **Python** | If `python-dotenv` isn’t installed, continue without crashing here |
| `load_dotenv()` | **`python-dotenv`** | Reads `.env` key=value pairs into process environment variables |
| `os.getenv("OPENROUTER_API_KEY")` | **Python stdlib (`os`)** | Reads an environment variable; returns `None` if missing |
| `raise ValueError(...)` | **Python** | Stops early with a clear error if the key isn’t set |

> Nothing agentic here — normal Python app setup so the key isn’t hardcoded. **Never print or share the key value.**

### 4) Configure the API client/provider (lines 27–37) — *OpenAI client + Agents SDK*
```python
set_default_openai_client(
    AsyncOpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=OPENROUTER_API_KEY,
        default_headers={
            "HTTP-Referer": "https://github.com/rahul/MyAgenticLab",
            "X-OpenRouter-Title": "MyAgenticLab Learning Project",
        },
    )
)
```
| Piece | Who provides it | What it does |
|---|---|---|
| `AsyncOpenAI(...)` | **`openai` package** | Asynchronous HTTP client that speaks the OpenAI API format |
| `base_url=...` | **`openai` client** | Points requests to OpenRouter instead of OpenAI’s default endpoint |
| `api_key=...` | **`openai` client** | Auth credential sent with requests |
| `default_headers={...}` | **`openai` client** | Extra HTTP headers (OpenRouter attribution/ranking) |
| `set_default_openai_client(...)` | **Agents SDK** | Tells the SDK to use this client for model calls |

**Split:** the `openai` library handles network/API mechanics; the Agents SDK uses it when talking to a model.

### 5) Defining tools (lines 39–53) — *Python functions wrapped as agent tools*
```python
@function_tool(name_override="say_hello", description_override="Say hello to someone")
def say_hello(name: str) -> str:
    return f"Hello, {name}! Welcome to agentic AI."
```
**Python parts**
- `def say_hello(name: str) -> str:` — function definition with **type hints** (annotations).
- `return f"Hello, {name}! ..."` — f-string and return value.
- The body is ordinary Python logic.

**SDK/agentic parts**
- `@function_tool(...)` — a **decorator** (Python syntax) provided by the **Agents SDK**. It wraps your function and registers it as a **tool** the agent can call.
- `name_override` / `description_override` — control how the tool is described to the model (name/description/schema).

**Why it matters:** the model can’t run arbitrary Python. You expose specific capabilities as tools; the model *requests* a tool call, and the SDK executes your Python function and feeds the result back. (`add` and `get_weather` follow the same pattern; a function docstring like in `add` can also help describe the tool.)

### 6) Creating an Agent (lines 55–63) — *Agents SDK + agentic concept*
```python
agent_hello = Agent(
    name="HelloAgent",
    model="openai/openrouter/free",
    tools=[say_hello],
    instructions="You are a friendly assistant. Say hello to users when asked.",
)
```
| Piece | Who provides it | What it does |
|---|---|---|
| `Agent(...)` | **Agents SDK** | Defines an agent configuration/object |
| `name` | **SDK** | Label (useful for logs/handoffs) |
| `model` | **SDK + routing** | Which LLM to use (routed via configured provider/OpenRouter here) |
| `tools=[say_hello]` | **SDK + your function** | Capabilities this agent may use |
| `instructions` | **SDK / prompt** | System-level guidance for the model |

**Concept:** an *agent* = model + instructions + tools (+ runtime loop). This line declares the agent; it doesn’t run it.

### 7) Running the agent (lines 65–70) — *Python async + Agents SDK runtime*
```python
async def main():
    print("=" * 60)
    print("OpenRouter Agent Tutorial — Agent 1: Simple Hello Agent")
    print("=" * 60)
    result = await Runner.run(agent_hello, "Say hello to Alice")
    print(f"\nAgent response:\n{result.final_output}")
```
**Python parts:** `async def` defines a coroutine; `print` is a built-in; `await` pauses until the operation completes; f-strings format output.

**SDK parts:** `Runner.run(...)` is the **agent runtime** — it sends input to the model, lets the model respond or request tool calls, executes tools, feeds results back, repeats as needed, and returns a result. `result.final_output` holds the final answer.

**Core agentic loop (SDK-managed, model-driven):** user input → model → (optional tool call → SDK runs Python tool → tool result back) → final response.

### 8) Program entry point (lines 72–73) — *Python idiom*
```python
if __name__ == "__main__":
    asyncio.run(main())
```
- `__name__ == "__main__"` is true only when the file is run directly.
- `asyncio.run(main())` starts the event loop and runs the async `main()` coroutine.

---

## Step-by-step trace: `Runner.run(agent_hello, "Say hello to Alice")`

Labels: **Python**, **Agents SDK**, **Network/Model (OpenRouter)**, **Agentic behavior**.

| Step | Where | What happens |
|---:|---|---|
| 1 | **Python (`asyncio`)** | `asyncio.run(main())` starts the event loop and runs `main()`. |
| 2 | **Python** | `main()` prints headers, then reaches `await Runner.run(agent_hello, "Say hello to Alice")`. |
| 3 | **Agents SDK (Runner)** | Starts an agent run. Collects `instructions`, user message `"Say hello to Alice"`, and the **tool schema** for `say_hello` (name, description, parameter `name: string`). |
| 4 | **SDK → Network** | Sends a request via the configured `AsyncOpenAI` client to OpenRouter for `openai/openrouter/free` with conversation + tool definitions. (Auth handled by client.) |
| 5 | **Network/Model** | LLM reads instructions, user text, and tools. **Agentic decision:** likely chooses to call `say_hello` with `name="Alice"`. |
| 6 | **Model → SDK** | Model returns a **tool call** (not final text), e.g. `function: say_hello`, `arguments: {"name": "Alice"}`. |
| 7 | **Agents SDK** | Detects tool call, matches it to the registered tool, and executes it locally. |
| 8 | **Python (your tool)** | `say_hello("Alice")` runs and returns `"Hello, Alice! Welcome to agentic AI."` |
| 9 | **SDK → Network** | Appends tool call + tool result to the conversation and sends a follow-up request to the model. |
| 10 | **Network/Model** | Model sees the tool result and generates the **final response** (e.g. `Hello, Alice! Welcome to agentic AI.`). No further tool calls. |
| 11 | **SDK → Python** | `Runner.run` returns a result object; control returns to `main()`. |
| 12 | **Python** | `print(... result.final_output)` outputs the final text; program exits. |

**What this shows:** the **model decides** when to use a tool; the **SDK orchestrates** the loop; **Python executes** the tool code.

> Note: this is the likely trace. A model could occasionally answer without calling the tool, but the SDK handles direct answers or one/more tool-call rounds.

---

## Observed run output (example)

```
============================================================
OpenRouter Agent Tutorial — Agent 1: Simple Hello Agent
============================================================

Agent response:
Hello, Alice! Welcome to agentic AI.
```

`[non-fatal] Tracing client error 401` may appear when tracing isn’t configured for OpenRouter — harmless; the agent run still completes.
