# `02-multi-tool.py` — Explained

**Source file:** `02-multi-tool.py`  
**Concept:** A single agent can be given **multiple tools** and choose the right one(s) based on the user’s request.  
**Goal:** Beginner-friendly explanation separating **Python**, **libraries/SDK**, and **agentic AI behavior**, plus a step-by-step trace.

---

## Big picture: who provides what?

| Layer | Provided by | Role in this file |
|---|---|---|
| **Python language** | Python itself | Imports, functions, decorators, strings/f-strings, type hints, `async/await`, `if` |
| **Python standard library** | `asyncio`, `os` | Run async code, read environment variables |
| **3rd-party packages** | `python-dotenv`, `openai` | Load `.env` (optional), provide an OpenAI-compatible async HTTP client |
| **OpenAI Agents SDK** | `agents` package | `Agent`, `@function_tool`, `Runner.run`, `set_default_openai_client` |
| **Agentic AI concepts** | Model + SDK runtime | Interpreting the request, selecting tools, calling one or more tools, combining results into an answer |
| **External service** | OpenRouter API | Runs the LLM (`openai/openrouter/free`) |

**Rule of thumb:** Python defines and executes your tool code; the SDK runs the agent loop; the model decides *which* tool(s) to use.

---

## Code walkthrough

### 1) Docstring and imports (lines 1–8)
```python
"""
Agent 3: Multi-Tool Agent — Agent with multiple tools
Concept: Agent can use any of its tools depending on the task
"""
from agents import Agent, function_tool, Runner
from agents import set_default_openai_client
from openai import AsyncOpenAI
import asyncio, os
```
- The triple-quoted string is a **Python** module docstring (documentation).
- `from ... import ...` / `import ...` are **Python** import statements.
- `agents` is the **Agents SDK**; `openai` is the **OpenAI Python client**; `asyncio` and `os` are **Python stdlib**.
- `import asyncio, os` is just Python syntax for importing multiple modules on one line.

### 2) Load `.env` and read the API key (lines 9–15)
```python
try:
    from dotenv import load_dotenv
    load_dotenv()
except: pass

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
if not OPENROUTER_API_KEY: raise ValueError("OPENROUTER_API_KEY missing")
```
- `try/except` — **Python** error handling. If `python-dotenv` isn’t installed, it skips loading `.env`.
- `load_dotenv()` — **`python-dotenv`** package: loads variables from `.env` into the environment.
- `os.getenv(...)` — **Python stdlib**: reads an environment variable.
- `if not OPENROUTER_API_KEY: raise ValueError(...)` — **Python** check to fail fast if the key is missing.

> No agentic logic here — just setup. (Never print or share the key value.)

### 3) Configure the API client (lines 17–21)
```python
set_default_openai_client(AsyncOpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=OPENROUTER_API_KEY,
    default_headers={"HTTP-Referer":"https://github.com/rahul/MyAgenticLab","X-OpenRouter-Title":"MyAgenticLab"},
))
```
- `AsyncOpenAI(...)` — **`openai` client**: async HTTP client using OpenAI-compatible API format, pointed at OpenRouter via `base_url`.
- `set_default_openai_client(...)` — **Agents SDK**: tells the SDK to use this client for model calls.
- This is provider/network configuration, not agent “thinking”.

### 4) Define two tools (lines 23–29)
```python
@function_tool(name_override="get_weather", description_override="Get weather for a city.")
def get_weather(city: str) -> str:
    return f"{city}: Sunny, 28°C"

@function_tool(name_override="add", description_override="Add two numbers")
def add(a: int, b: int) -> int:
    return a + b
```
- `def ...` — **Python** function definitions. `city: str`, `a: int, b: int`, and `-> str/int` are **type hints**.
- `f"{city}: Sunny, 28°C"` and `a + b` — plain **Python** expressions/logic.
- `@function_tool(...)` — **Agents SDK decorator** that wraps each function as a tool the model can call. The name/description (and inferred parameter schema) help the model choose the right tool.

**Key difference from a single-tool agent:** the SDK exposes *multiple* tool schemas, so the model can pick between them (or use more than one) depending on the request.

### 5) Create the multi-tool agent (lines 31–36)
```python
agent = Agent(
    name="MultiToolBot",
    model="openai/openrouter/free",
    tools=[get_weather, add],
    instructions="You are a helpful assistant. You have two tools: get_weather (for city weather) and add (for math). Use the right tool for the task.",
)
```
- `Agent(...)` — **Agents SDK** object describing the agent.
- `tools=[get_weather, add]` — both tools are available to this agent.
- `instructions` — guidance for the model (system-level behavior). Good instructions make tool selection more reliable, but the **model still decides** which tool to call.

**Agentic concept:** given multiple capabilities, the agent selects appropriate actions for the task instead of you hardcoding “if weather then call X”.

### 6) Run the agent (lines 38–40)
```python
async def main():
    result = await Runner.run(agent, "What is the weather in Tokyo? and what's 7 + 3?")
    print("Agent result:", result.final_output)
```
- `async def` / `await` — **Python** async syntax for operations that wait on network/model calls.
- `Runner.run(...)` — **Agents SDK runtime**: manages the conversation with the model, tool calls, and returns the final result.
- `result.final_output` — **SDK**: the agent’s final user-facing answer.
- The prompt contains **two sub-tasks** (weather in Tokyo, and 7 + 3), which encourages use of both tools.

### 7) Entry point (lines 42–43)
```python
if __name__ == "__main__":
    asyncio.run(main())
```
- Standard **Python** pattern to run the async `main()` when the file is executed directly.

---

## Step-by-step trace: `"What is the weather in Tokyo? and what's 7 + 3?"`

This is the **likely** flow; exact ordering/wording can vary by model.

| Step | Where | What happens |
|---:|---|---|
| 1 | **Python (`asyncio`)** | `asyncio.run(main())` starts the event loop and runs `main()`. |
| 2 | **Python** | `main()` calls `await Runner.run(agent, "What is the weather in Tokyo? and what's 7 + 3?")`. |
| 3 | **Agents SDK (Runner)** | Builds the run: agent instructions, user message, and **schemas for both tools** (`get_weather(city: str)`, `add(a: int, b: int)`). |
| 4 | **SDK → Network** | Sends request to the model (via OpenRouter) with the conversation and available tools. |
| 5 | **Network/Model (agentic decision)** | Model parses the request as two tasks: (a) weather for Tokyo → `get_weather`, (b) 7 + 3 → `add`. It decides to call the needed tools. |
| 6 | **Model → SDK** | Model responds with **tool call(s)**. Depending on model/SDK behavior this may be: **two tool calls in one response** (e.g. `get_weather({"city":"Tokyo"})` and `add({"a":7,"b":3})`) or **sequential calls** across turns. |
| 7 | **Agents SDK** | Matches each tool call to the corresponding Python function and executes it locally. |
| 8 | **Python (your tools)** | `get_weather("Tokyo")` returns `"Tokyo: Sunny, 28°C"`. `add(7, 3)` returns `10`. |
| 9 | **SDK → Network** | Sends tool results back to the model (appended to the conversation) so it can compose a final answer. |
| 10 | **Network/Model** | Model combines both results into a single user-facing response, e.g. reporting Tokyo’s weather and that 7 + 3 = 10. If it made only one tool call earlier, it may request the second now and steps 7–9 repeat. |
| 11 | **SDK → Python** | `Runner.run` returns when the model produces a final answer (no more tool calls). |
| 12 | **Python** | `print("Agent result:", result.final_output)` outputs the combined answer; program exits. |

### What this illustrates
- **Tool selection:** the model chooses `get_weather` vs `add` based on intent (weather vs math).
- **Multi-tool use:** one user turn can require **multiple tools**; the SDK can handle multiple tool calls/results in the loop.
- **Composition:** the model synthesizes tool outputs into one coherent reply.

> Note: tool-call order and whether calls happen in parallel or sequentially can vary. The important idea is that the SDK executes requested tools and the model uses their results to answer. A non-fatal tracing 401 warning may appear if tracing isn’t configured; it doesn’t affect the run.
