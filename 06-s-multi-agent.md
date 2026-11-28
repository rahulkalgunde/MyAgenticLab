# `06-s-multi-agent.py` — Explained

**Source file:** `06-s-multi-agent.py`  
**Concept:** A single agent using multiple tools in sequence to solve a research-style task (a simple form of multi-step orchestration).  
**Audience:** Beginners to Python and Agentic AI.

> **Note:** Despite the name “Multi-Agent”, this file actually defines **one agent** with two tools (`search_wikipedia`, `analyze_text`). It demonstrates multi-*tool* orchestration inside one agent, not SDK handoffs between multiple agents. See `06-handoffs.py` for true multi-agent handoffs.

---

## Big picture: who provides what?

| Layer | Provided by | Role |
|---|---|---|
| **Python** | Language + `asyncio` | Functions, async flow |
| **OpenAI client** | `openai` package | Points to local Ollama (`localhost:11434/v1`) |
| **Agents SDK** | `agents` | `Agent`, `@function_tool`, `Runner.run`, tracing/client setup |
| **Agentic AI** | Model | Decides to search first, then analyze results |
| **Ollama** | Local service | Runs the local model |

---

## Walkthrough

### 1) Two simulated tools
```python
@function_tool(name_override="search_wikipedia", ...)
def search_wikipedia(topic: str) -> str:
    return f"Search results for '{topic}': ..."

@function_tool(name_override="analyze_text", ...)
def analyze_text(text: str) -> str:
    return f"Analysis of text: '{text[:50]}...' ..."
```
- **Python:** normal functions returning strings (simulated results).
- **SDK:** exposes them as tools the model can call.

### 2) One agent with both tools and instructions
```python
agent = Agent(
    name="MultiAgent",
    model="qwen2.5-coder:7b",
    tools=[search_wikipedia, analyze_text],
    instructions="...Search for information using search_wikipedia, then analyze the results using analyze_text.",
)
```
- **Agentic pattern:** instructions suggest a workflow: search → analyze.
- **Model decides:** when/how to call tools (and in what order).

### 3) Run
`Runner.run(agent, "What are the key features of photosynthesis?")` executes the loop.

## Likely trace

| Step | Where | What happens |
|---:|---|---|
| 1 | **SDK** | Sends prompt + both tool schemas. |
| 2 | **Model** | Calls `search_wikipedia(topic="photosynthesis")`. |
| 3 | **Python tool** | Returns simulated search results. |
| 4 | **Model** | Calls `analyze_text(text=...)` on the results. |
| 5 | **Python tool** | Returns simulated analysis. |
| 6 | **Model** | Combines everything into final answer. |

## Key takeaway

A single agent can perform multi-step workflows by calling multiple tools. The *tools* are Python capabilities; the *sequencing* is an agentic decision guided by instructions.