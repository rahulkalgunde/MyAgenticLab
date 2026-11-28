# `14-multi-agent-manager.py` — Explained

**Source file:** `14-multi-agent-manager.py`  
**Concept:** **Manager/orchestrator pattern** — one manager agent delegates to specialized sub-agents.  
**Audience:** Beginners to Python and Agentic AI.

---

## Big picture: who provides what?

| Layer | Provided by | Role |
|---|---|---|
| **Python** | `asyncio`, print formatting | Runs demo/tests |
| **Agents SDK** | `Agent`, `handoffs`, `Runner.run` | Defines agents and delegation mechanism |
| **Agentic AI** | Model routing decision | Manager chooses which specialist should respond |
| **OpenRouter** | LLM service | Generates responses |

---

## Walkthrough

### 1) Specialized sub-agents
```python
greeter = Agent(name="GreeterSub", ..., instructions="...greeting specialist...")
researcher = Agent(name="ResearchSub", ..., instructions="...research expert...")
analyst = Agent(name="AnalystSub", ..., instructions="...data analyst...")
```
- **SDK:** three separate agents with focused instructions.
- **Design:** specialization makes behavior clearer and easier to maintain.

### 2) Manager/orchestrator
```python
orchestrator = Agent(
    name="Orchestrator",
    model="openai/openrouter/free",
    handoffs=[greeter, researcher, analyst],
    instructions="...delegate to GreeterSub / ResearchSub / AnalystSub..."
)
```
- **SDK `handoffs`:** available delegation targets.
- **Agentic pattern:** manager routes tasks based on intent.

### 3) Three tests
The script sends greeting, question, and analysis prompts to show routing.

## Likely trace

| User input | Manager decision | Final responder |
|---|---|---|
| “Hello! Welcome!” | Greeting intent | `GreeterSub` |
| “What is photosynthesis?” | Information request | `ResearchSub` |
| “Analyze these numbers...” | Analysis intent | `AnalystSub` |

## Key takeaway

This is the same core idea as handoffs, framed as a **manager pattern**. It scales well: add new specialists and update routing instructions. The hard part is clear boundaries and good routing instructions/evals. Also note: handoff quality depends on model behavior — always test with representative prompts.