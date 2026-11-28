# `03-s-ollama-agent.py` — Explained

**Source file:** `03-s-ollama-agent.py`  
**Concept:** An early/alternate-style local Ollama agent example.  
**Audience:** Beginners to Python and Agentic AI.

> **Important note:** This file uses `from openai_agents import Agent, Tool` and `agent.run(...)` / `result.text`, which is **not the same API style** as the rest of this project’s OpenAI Agents SDK examples (`from agents import Agent, function_tool, Runner`, `Runner.run`, `result.final_output`). It may be outdated or depend on a different package. Treat it as a historical/reference example, not the preferred pattern.

---

## Big picture: who provides what?

| Layer | Provided by | Role in this file |
|---|---|---|
| **Python language** | Python itself | Functions, async/await, variables, print |
| **3rd-party package (as written)** | `openai_agents` / `openai` | Older/alternate agent API shown in this file |
| **Agentic AI concept** | Model + tools | Model uses tools and generates response |
| **Local service** | Ollama | Intended local model backend |

---

## What the code tries to do

### 1) Define plain Python tools
```python
def get_weather(city: str) -> str:
    """Returns weather info for a city."""
    return f"{city}: Sunny, 28°C — perfect for a walk!"
```
This is normal Python. `add(a, b)` is similar.

### 2) Wrap tools in `Tool(...)`
```python
WeatherTool = Tool(
    name="get_weather",
    description="Get a quick weather forecast for any city.",
    function=get_weather,
)
```
- **Tool wrapper (library concept):** exposes a Python function to the agent with a name and description.
- In the current Agents SDK style used elsewhere in this repo, you’d typically use `@function_tool` instead.

### 3) Create agent with `base_url` on Agent
```python
agent = Agent(
    name="HelperBot",
    model="ollama/llama3.2:3b",
    base_url="http://localhost:11434/v1",
    tools=[WeatherTool, CalcTool],
)
```
This passes `base_url` directly to `Agent(...)`. The modern pattern in this repo is `set_default_openai_client(AsyncOpenAI(...))` + `Agent(...)`.

### 4) Run with `agent.run(...)`
```python
result = await agent.run("...")
print(result.text)
```
Again, different from `Runner.run(...)` and `result.final_output` used in the main SDK examples.

---

## Why this matters

When learning Agentic AI, it’s easy to confuse:
- **Python syntax** (functions, async, classes)
- **A specific SDK’s API** (class names, method names, result fields)
- **The agentic concept** (model + tools + loop)

The concept is the same across SDKs, but the API can differ. For this repo, prefer the `agents` SDK pattern shown in `step01_first_agent.py`, `02-multi-tool.py`, etc.

## Key takeaway

Use this file as a “what an older/alternate API looked like” reference. For working, consistent examples in this project, follow the `from agents import Agent, function_tool, Runner` pattern.