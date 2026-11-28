# `04-structured-output.py` — Explained

**Source file:** `04-structured-output.py`  
**Intended concept:** **Structured output** — instead of getting back free-form text, ask the agent to return data in a specific shape (for example, a Pydantic model).  
**Audience:** Beginners to Python and Agentic AI.

> **Important note:** This file introduces the structured-output idea, but the current code is **incomplete**. It defines a `WeatherReport` Pydantic model but does **not** pass `output_type=WeatherReport` to the `Agent`. As written, the agent will return normal text in `result.final_output`. See the “What’s missing / correct pattern” section below. For a working version, see `05-structured-output.py`.

---

## Big picture: who provides what?

| Layer | Provided by | Role in this file |
|---|---|---|
| **Python language** | Python itself | `import`, `try/except`, `class`, type hints, `async/await`, `if`, `print` |
| **Python standard library** | `asyncio`, `os` | Run async code, read environment variables |
| **3rd-party packages** | `python-dotenv`, `openai`, `pydantic` | Load `.env`; OpenAI-compatible client; define/validate data models |
| **OpenAI Agents SDK** | `agents` package | `Agent`, `Runner.run`, `set_default_openai_client` (and `output_type` support, when used) |
| **Agentic AI concept** | Model + SDK | Agent understands the request and produces an answer; with structured output, the SDK/model are guided to return data matching a schema |
| **External service** | OpenRouter API | Runs the LLM (`openai/openrouter/free`) |

**Rule of thumb:** Python/Pydantic define the *shape* of data. The Agents SDK tells the model to produce that shape. The model generates the content.

---

## Code walkthrough

### 1) Docstring and imports (lines 1–13)

```python
"""
Agent 5: Structured Output Agent — Using output_type
Concept: Agent returns structured data (e.g., Pydantic model)
"""
from agents import Agent, function_tool, Runner
from agents import set_default_openai_client
from openai import AsyncOpenAI
import asyncio, os
try:
    from dotenv import load_dotenv
    load_dotenv()
except:
    pass
```

**Python:**
- The `"""..."""` text is a module docstring (documentation).
- `import ...` / `from ... import ...` loads modules/names.
- `try/except: pass` means “try loading dotenv; if it fails, continue anyway”.

**Libraries/SDK:**
- `agents` = OpenAI Agents SDK. (`function_tool` is imported but not used in this file.)
- `openai` = OpenAI Python client.
- `dotenv` = loads `.env` values into environment variables.

### 2) API key setup (lines 15–23)

```python
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
if not OPENROUTER_API_KEY:
    raise ValueError("OPENROUTER_API_KEY missing")

set_default_openai_client(AsyncOpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=OPENROUTER_API_KEY,
    default_headers={"HTTP-Referer":"https://github.com/rahul/MyAgenticLab","X-OpenRouter-Title":"MyAgenticLab"},
))
```

**Python:** `os.getenv()` reads an environment variable; `if not ...: raise ValueError(...)` stops early with a clear error.

**OpenAI client / SDK:** `AsyncOpenAI(...)` creates an async client pointed at OpenRouter. `set_default_openai_client(...)` tells the Agents SDK to use it. This is connection/config setup, not agent reasoning.

> Never hardcode or expose the API key.

### 3) Pydantic model — the intended structure (lines 25–41)

```python
# Define structured output using Pydantic
try:
    from pydantic import BaseModel
except ImportError:
    pass

try:
    from pydantic import BaseModel

    class WeatherReport(BaseModel):
        city: str
        temperature: int
        condition: str

except ImportError:
    class DummyReport:
        pass
```

**Python:**
- `class WeatherReport(BaseModel):` defines a class named `WeatherReport`.
- `city: str`, `temperature: int`, `condition: str` are **type annotations** declaring expected field names and types.

**Pydantic (3rd-party library):**
- `BaseModel` is Pydantic’s base class for data models. It can validate/parse data into typed Python objects.
- A `WeatherReport` object is meant to look like: `city="Tokyo"`, `temperature=28`, `condition="Sunny"`.

**Agentic/SDK relevance (intended):** the Agents SDK can use a Pydantic model as `output_type` so the model is instructed to return data matching that schema.

> **Cleanup note:** this block imports Pydantic twice and defines `DummyReport` but never uses it. That’s redundant; a simple `from pydantic import BaseModel` and one class definition is enough.

### 4) Agent definition (lines 43–47)

```python
agent = Agent(
    name="WeatherBot",
    model="openai/openrouter/free",
    instructions="When asked about weather, provide the city, temperature, and condition.",
)
```

**Agents SDK:**
- `Agent(...)` creates an agent configuration.
- `name` labels the agent.
- `model` selects the LLM.
- `instructions` tell the model how to behave.

**What’s missing:** there is no `output_type=WeatherReport`. Because of that, the SDK is not enforcing the Pydantic structure. The model may return plain text.

### 5) Running the agent (lines 49–54)

```python
async def main():
    result = await Runner.run(agent, "Give me weather info for Tokyo")
    print("Agent result:", result.final_output)

if __name__ == "__main__":
    asyncio.run(main())
```

**Python:** `async def`/`await` handle async execution; `print` displays output; `asyncio.run(main())` starts the async program.

**Agents SDK:** `Runner.run(...)` executes the agent loop. `result.final_output` contains the final answer. In this current file, that will usually be a **string/text** response, not a validated `WeatherReport` object.

---

## What’s missing / correct pattern

To actually get structured output, pass the Pydantic model as `output_type`:

```python
from pydantic import BaseModel

class WeatherReport(BaseModel):
    city: str
    temperature: int
    condition: str

agent = Agent(
    name="WeatherBot",
    model="openai/openrouter/free",
    output_type=WeatherReport,  # <-- key line
    instructions="When asked about weather, provide city, temperature, and condition.",
)

result = await Runner.run(agent, "Give me weather info for Tokyo")
print(result.final_output)          # WeatherReport object (typed)
print(result.final_output.city)     # "Tokyo" (field access)
print(result.final_output.temperature)
```

**What changes conceptually:**
- Without `output_type`: model replies in free-form text (human-readable, but harder for code to reliably parse).
- With `output_type`: SDK/model aim to produce data matching the schema; `result.final_output` becomes a typed object you can use in Python (`.city`, `.temperature`, etc.).

See `05-structured-output.py` for the working version.

---

## Likely step-by-step trace (as the file is currently written)

Prompt: `"Give me weather info for Tokyo"`

| Step | Where | What happens |
|---:|---|---|
| 1 | **Python** | `asyncio.run(main())` starts the program. |
| 2 | **Agents SDK** | `Runner.run` builds a request with agent instructions and the user message. No tools; no `output_type` schema enforced. |
| 3 | **Network/Model** | Model receives the prompt and instructions asking for city, temperature, condition. |
| 4 | **Model (agentic behavior)** | The model generates an answer. Since no strict output type is enforced, it likely returns **plain text** (possibly formatted nicely). |
| 5 | **SDK/Python** | `Runner.run` returns; `print("Agent result:", result.final_output)` prints the text. |

## Likely trace if `output_type=WeatherReport` were used

| Step | Where | What happens |
|---:|---|---|
| 1 | **Python/Pydantic** | `WeatherReport` defines the expected shape: `city:str`, `temperature:int`, `condition:str`. |
| 2 | **Agents SDK** | `Runner.run` sends instructions + user message + structured output schema/constraint derived from `WeatherReport`. |
| 3 | **Model** | Model generates data that fits the required structure. |
| 4 | **SDK/Pydantic** | SDK validates/parses the response into a `WeatherReport` object. |
| 5 | **Python** | Your code can safely access `result.final_output.city`, `.temperature`, `.condition`. |

---

## Key takeaway

- **Plain text output** is easy for humans but messy for code.
- **Structured output** (`output_type` + Pydantic model) makes agent responses **predictable and type-safe** for Python code to use.
- In this file, the Pydantic model is defined but **not connected** to the agent — that’s the main learning gap to notice.
