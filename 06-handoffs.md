# `06-handoffs.py` — Explained

**Source file:** `06-handoffs.py`  
**Concept:** **Handoffs** — one “orchestrator” agent can delegate work to specialized agents.  
**Audience:** Beginners to Python and Agentic AI.

---

## Big picture: who provides what?

| Layer | Provided by | Role |
|---|---|---|
| **Python** | Language + `asyncio`, `os` | Program structure, async execution |
| **dotenv/openai** | 3rd-party packages | Env loading, OpenRouter client |
| **Agents SDK** | `agents` | `Agent`, `Runner.run`, `handoffs`, tracing/client setup |
| **Agentic AI** | Model decisions | Orchestrator decides *which* agent should handle the request |
| **OpenRouter** | LLM service | Runs model responses |

---

## Walkthrough

### 1) Define specialized agents
```python
greeter_agent = Agent(
    name="GreeterAgent",
    model="openai/openrouter/free",
    instructions="You are a friendly greeter. Always greet people warmly.",
)

researcher_agent = Agent(
    name="ResearchAgent",
    model="openai/openrouter/free",
    instructions="You are a research expert. Provide concise factual answers.",
)
```
- **SDK:** each `Agent` has its own name and instructions.
- **Agentic design:** split responsibilities — greeting vs research.

### 2) Define orchestrator with `handoffs`
```python
orchestrator_agent = Agent(
    name="OrchestratorAgent",
    model="openai/openrouter/free",
    handoffs=[greeter_agent, researcher_agent],
    instructions=(
        "You are an orchestrator. When users greet someone, handoff to GreeterAgent. "
        "When users ask for information/research, handoff to ResearchAgent. "
        "Start by analyzing what the user needs."
    ),
)
```
- **SDK `handoffs=[...]`:** makes these agents available as delegation targets.
- **Agentic concept:** the orchestrator doesn’t need to do everything; it routes the task to the best specialist.

### 3) Run two tests
```python
result = await Runner.run(orchestrator_agent, "Hello! Nice to meet you.")
...
result = await Runner.run(orchestrator_agent, "What are the key features of photosynthesis?")
```
- **SDK:** same `Runner.run` API.
- **Model behavior:** first prompt should trigger handoff to greeter; second to researcher (model-dependent, but instructions guide it).

---

## Likely trace (Test 1: greeting)

| Step | Where | What happens |
|---:|---|---|
| 1 | **SDK** | Sends “Hello! Nice to meet you.” to `OrchestratorAgent` with handoff options. |
| 2 | **Model** | Recognizes greeting intent; chooses handoff to `GreeterAgent`. |
| 3 | **SDK** | Transfers control/conversation to `GreeterAgent`. |
| 4 | **GreeterAgent model** | Produces warm greeting response. |
| 5 | **SDK/Python** | Final output returned and printed. |

## Key takeaway

**Handoffs = delegation.** Use them when different tasks need different expertise/instructions. The orchestrator routes; specialists handle. This keeps prompts simpler and behavior more modular.