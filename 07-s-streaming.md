# `07-s-streaming.py` — Explained

**Source file:** `07-s-streaming.py`  
**Concept:** Demonstrates regular `Runner.run()` output and notes where streaming fits in.  
**Audience:** Beginners to Python and Agentic AI.

> **Note:** This file is named “Streaming Agent Output”, but it mainly calls `Runner.run()` (non-streaming final result). It includes comments explaining that true streaming uses a different API. For an actual streaming example, see `08-streaming.py` (`Runner.run_streamed`).

---

## Big picture: who provides what?

| Layer | Provided by | Role |
|---|---|---|
| **Python** | `asyncio`, `print` | Run async code, display output |
| **OpenAI client** | `openai` | Connects to local Ollama endpoint |
| **Agents SDK** | `agents` | `Agent`, `@function_tool`, `Runner.run` |
| **Agentic AI** | Model | Chooses to call `get_fact` tool and responds |

---

## Walkthrough

### Tool
```python
@function_tool(name_override="get_fact", description_override="Get a random fact")
def get_fact(topic: str) -> str:
    facts = {"space": ..., "animals": ..., "history": ...}
    return facts.get(topic, f"No fact available for '{topic}'")
```
- **Python:** dictionary lookup and return.
- **SDK:** tool wrapper for the model.

### Agent and run
```python
agent = Agent(name="FactBot", model="qwen2.5-coder:7b", tools=[get_fact])
result = await Runner.run(agent, "Tell me a fact about space")
print(result.final_output)
```
- **SDK `Runner.run`:** waits for the complete final result.

### “Streaming” section
The code prints a note that true streaming uses a different API. This is important because beginners often expect `Runner.run()` to print tokens as they arrive — it doesn’t.

## Key takeaway

- **`Runner.run()`** = get final result after completion.
- **Streaming** (see `08-streaming.py`) = consume incremental events/chunks as they are generated.  
The SDK provides both patterns; choose based on UX needs.