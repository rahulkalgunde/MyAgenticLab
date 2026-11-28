# `03-s-ollama-agent-fixed.py` — Explained

**Source file:** `03-s-ollama-agent-fixed.py`  
**Concept:** Run an OpenAI Agents SDK agent against a **local Ollama** model using an OpenAI-compatible endpoint.  
**Audience:** Beginners to Python and Agentic AI.

---

## Big picture: who provides what?

| Layer | Provided by | Role in this file |
|---|---|---|
| **Python language** | Python itself | Functions, decorators, async/await, imports |
| **Python standard library** | `asyncio` | Runs the async `main()` |
| **3rd-party package** | `openai` | Async client configured to talk to Ollama’s OpenAI-compatible API |
| **OpenAI Agents SDK** | `agents` package | `Agent`, `@function_tool`, `Runner.run`, client/tracing setup |
| **Agentic AI concept** | Local model + tools | Model decides when to call tools; SDK orchestrates the loop |
| **Local service** | Ollama (`localhost:11434`) | Runs the actual model locally (e.g. `qwen2.5-coder:7b`) |

---

## Code walkthrough

### 1) Client points to Ollama, not OpenRouter
```python
set_default_openai_client(
    AsyncOpenAI(
        base_url="http://localhost:11434/v1",  # Ollama REST endpoint
        api_key="ollama",  # pragma: allowlist secret  # Dummy key (Ollama ignores it)
    )
)
set_tracing_disabled(True)
```
- **OpenAI client:** still used, but `base_url` points to local Ollama.
- **Why `api_key="ollama"`?** <!-- pragma: allowlist secret --> The client expects a key parameter; Ollama typically ignores it. It’s a dummy placeholder, not a real secret.
- **SDK:** uses this client for all model calls.

### 2) Tools are normal Python functions
```python
@function_tool(name_override="get_weather", description_override="Get weather for a city.")
def get_weather(city: str) -> str:
    return f"{city}: Sunny, 28°C — perfect for a walk!"

@function_tool(name_override="add", description_override="Add two numbers.")
def add(a: int, b: int) -> int:
    return a + b
```
- **Python:** real function logic.
- **SDK:** decorators expose them as tools.

### 3) Agent uses a local model name
```python
agent = Agent(
    name="HelperBot",
    model="qwen2.5-coder:7b",
    tools=[get_weather, add],
)
```
- **SDK:** agent config.
- **Model choice:** `qwen2.5-coder:7b` is the model name available in Ollama. This depends on your local Ollama having that model pulled and running.

### 4) Run
```python
result = await Runner.run(agent, "What's the weather in Tokyo?")
print(result.final_output)
```
Same SDK runtime pattern: send prompt, model may call tool, SDK executes tool, model returns final answer.

---

## Likely trace

| Step | Where | What happens |
|---:|---|---|
| 1 | **Python** | Configures client to `localhost:11434/v1`. |
| 2 | **SDK** | Sends prompt + tool schemas to local Ollama model. |
| 3 | **Local model** | Decides to call `get_weather` for Tokyo (if tool calling is supported well by the model). |
| 4 | **SDK/Python** | Runs `get_weather("Tokyo")` and returns result. |
| 5 | **Local model** | Produces final natural-language response. |
| 6 | **Python** | Prints output. |

## Key takeaway

The Agents SDK pattern stays the same; only the **model provider/backend** changes. Here, instead of OpenRouter over the internet, you point the OpenAI-compatible client at a local Ollama server. Tool-calling quality depends on the local model’s capabilities.