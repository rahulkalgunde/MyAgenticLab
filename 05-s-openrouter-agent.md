# `05-s-openrouter-agent.py` — Explained

**Source file:** `05-s-openrouter-agent.py`  
**Concept:** Configure the OpenAI Agents SDK to use **OpenRouter** (an OpenAI-compatible API gateway) with a free model.  
**Audience:** Beginners to Python and Agentic AI.

---

## Big picture: who provides what?

| Layer | Provided by | Role |
|---|---|---|
| **Python** | Python + stdlib (`asyncio`, `os`) | Program flow, env vars, async execution |
| **python-dotenv** | 3rd-party package | Loads `OPENROUTER_API_KEY` from `.env` |
| **openai package** | 3rd-party package | `AsyncOpenAI` client pointed at OpenRouter |
| **Agents SDK** | `agents` package | Agent, tools, Runner, tracing disable |
| **Agentic AI** | Model + SDK loop | Decides when to call `get_weather`/`add` |
| **OpenRouter** | External service | Routes request to a free model |

---

## Walkthrough

### 1) Load key safely
```python
from dotenv import load_dotenv
load_dotenv()
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
if OPENROUTER_API_KEY is None:
    raise ValueError("OPENROUTER_API_KEY not found...")
```
- **Python/dotenv:** read secret from environment, never hardcode it.

### 2) Point the OpenAI client at OpenRouter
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
set_tracing_disabled(True)
```
- **OpenAI client:** uses OpenAI-compatible API format, but sends requests to OpenRouter.
- **Headers:** optional OpenRouter attribution/ranking headers.
- **SDK:** `set_default_openai_client` makes all agent model calls use this client.

### 3) Tools and agent
```python
@function_tool(name_override="get_weather", ...)
def get_weather(city: str) -> str: ...

agent = Agent(
    name="OpenRouterHelper",
    model="openai/openrouter/free",
    tools=[get_weather, add],
)
```
- **Python:** tool logic.
- **SDK:** tool wrapping and agent definition.
- **Model string:** `openai/openrouter/free` tells the SDK/provider route to use OpenRouter’s free router.

### 4) Run
```python
result = await Runner.run(agent, "What's the weather in Tokyo?")
print(result.final_output)
```
Standard SDK agent loop.

## Key takeaway

You can reuse the same Agents SDK code with different OpenAI-compatible providers by changing the client `base_url`, `api_key`, and `model`. The agent pattern (tools + instructions + Runner) stays the same.