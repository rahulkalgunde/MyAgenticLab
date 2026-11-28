# `15-evaluation.py` — Explained

**Source file:** `15-evaluation.py`  
**Concept:** **Tracing and evaluation** — inspect what happened during an agent run (tool calls, turns, outputs) to debug and improve it.  
**Audience:** Beginners to Python and Agentic AI.

---

## Big picture: who provides what?

| Layer | Provided by | Role |
|---|---|---|
| **Python** | `print`, list comprehensions | Displays run metadata |
| **Agents SDK** | `Runner.run`, `result.new_items`, `result.last_agent`, tracing features | Captures run details and (optionally) exports traces |
| **Agentic AI** | Model | Chooses tools and produces final answer |
| **OpenAI tracing backend** | External (when configured) | Stores/visualizes traces in OpenAI dashboard |

---

## Walkthrough

### 1) Tracing setup
```python
from agents import ..., set_tracing_disabled
...
set_tracing_disabled(True)
```
- **SDK:** tracing can be enabled/disabled. In this project/OpenRouter setup, tracing is disabled to avoid 401 noise. The comments in the file describe what tracing *would* capture when enabled.

### 2) Tools and agent
```python
@function_tool(...): get_weather(...)
@function_tool(...): add(...)
agent = Agent(name="TraceBot", model="openai/openrouter/free", tools=[get_weather, add], ...)
```
Simple tools give the model reasons to make tool calls, which are useful to inspect.

### 3) Run and inspect metadata
```python
result = await Runner.run(agent, "What's the weather in Tokyo? Also, what is 15 + 27?")
print(len(result.new_items))
print([item.type for item in result.new_items if 'tool' in item.type.lower()])
print(result.last_agent.name)
```
- **SDK result object:** contains run items/history metadata.
- **Python:** filters and prints it. This is a lightweight local “evaluation/debug” view.

---

## Likely trace

| Step | Where | What happens |
|---:|---|---|
| 1 | **Model** | Calls `get_weather` for Tokyo and `add` for 15+27 (possibly parallel/sequential). |
| 2 | **SDK/Python** | Executes tools, returns results to model. |
| 3 | **Model** | Produces final combined answer. |
| 4 | **Python** | Prints answer and metadata (turns, tool-related items, last agent). |

## Key takeaway

Evaluation/debugging is essential in agentic AI because model behavior is probabilistic. Use traces/metadata to see *what the agent did*, not just *what it said*. Even with tracing export disabled, SDK run metadata can help you inspect tool usage and flow. For real evaluation, also add test cases, expected outputs/rubrics, and regression checks.