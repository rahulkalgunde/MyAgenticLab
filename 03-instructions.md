# `03-instructions.py` — Explained

**Source file:** `03-instructions.py`  
**Concept:** **Instructions** (system prompt) shape how an agent behaves — tone, style, and decision-making.  
**Audience:** Beginners to Python and Agentic AI.

---

## Big picture: who provides what?

| Layer | Provided by | Role in this file |
|---|---|---|
| **Python language** | Python itself | Strings, functions, decorators, async/await, imports |
| **Python standard library** | `asyncio`, `os` | Async runtime, environment variables |
| **3rd-party packages** | `python-dotenv`, `openai` | Load `.env`; API client for OpenRouter |
| **OpenAI Agents SDK** | `agents` package | `Agent`, `@function_tool`, `Runner.run`, client setup, tracing disable |
| **Agentic AI concept** | Model behavior | Instructions guide how the model responds and when it uses tools |
| **External service** | OpenRouter | Runs the LLM |

---

## Code walkthrough

### 1) Normal setup
The top section (imports, `.env` loading, `OPENROUTER_API_KEY` check, `AsyncOpenAI` + `set_default_openai_client`, `set_tracing_disabled(True)`) is the same boilerplate seen in earlier agents: **Python** + **dotenv/openai** + **Agents SDK** setup.

### 2) A simple tool
```python
@function_tool(name_override="say_hello", description_override="Say hello")
def say_hello(name: str) -> str:
    return f"Hello, {name}! Star"
```
- **Python:** returns a greeting string.
- **SDK:** `@function_tool` exposes it as a callable tool for the model.
- **Note:** the tool always returns `"Star"` at the end — that’s just hardcoded Python behavior in this example.

### 3) The important part: `instructions`
```python
agent = Agent(
    name="FriendlyBot",
    model="openai/openrouter/free",
    tools=[say_hello],
    instructions=(
        "You are an enthusiastic, cheerful assistant. "
        "Always use emojis. Greet people warmly. "
        "If someone asks a question, answer it with excitement!"
    ),
)
```
- **SDK field `instructions`:** sent to the model as high-level behavior guidance (like a system prompt).
- **Agentic concept:** instructions influence *how* the model answers, not just *what* tools exist. Same tools + different instructions = different personality/behavior.

### 4) Run
```python
result = await Runner.run(agent, "Say hello to Rahul and explain in detail who you are and what you can do for me.")
print("Agent result:", result.final_output)
```
- **SDK:** `Runner.run` executes the agent loop.
- **Model:** will try to follow the enthusiastic/emoji/warm instructions, and may call `say_hello` if useful.

---

## Likely step-by-step trace

| Step | Where | What happens |
|---:|---|---|
| 1 | **Python/SDK** | Client configured, agent created with instructions and `say_hello` tool. |
| 2 | **SDK -> Model** | Sends instructions + user prompt + tool schema. |
| 3 | **Model (agentic)** | Interprets persona from instructions (“enthusiastic, cheerful, emojis”). Decides whether to call `say_hello`. |
| 4 | **SDK/Python (optional tool call)** | If model calls `say_hello("Rahul")`, Python returns `"Hello, Rahul! Star"`. |
| 5 | **Model** | Produces final, detailed, enthusiastic response (possibly incorporating the tool result). |
| 6 | **Python** | Prints `result.final_output`. |

## Key takeaway

**Instructions are behavior design.** They don’t replace tools or code, but they strongly influence the agent’s style and choices. Good instructions are clear, specific, and aligned with the task.