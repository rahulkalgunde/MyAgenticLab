# `05-structured-output.py` — Explained

**Source file:** `05-structured-output.py`  
**Concept:** **Structured output** — make the agent return typed, validated data using a Pydantic model (`output_type`).  
**Audience:** Beginners to Python and Agentic AI.

---

## Big picture: who provides what?

| Layer | Provided by | Role |
|---|---|---|
| **Python** | Language + stdlib (`asyncio`, `os`) | Classes, type hints, async, printing |
| **Pydantic** | 3rd-party package | `BaseModel` defines and validates data shape |
| **OpenAI Agents SDK** | `agents` | `Agent(output_type=...)`, `Runner.run`, client/tracing setup |
| **Agentic AI** | Model + SDK | Model generates content that must fit the schema |
| **OpenRouter** | External LLM service | Produces the response |

---

## Walkthrough

### 1) Define the output schema with Pydantic
```python
from pydantic import BaseModel

class WeatherReport(BaseModel):
    city: str
    temperature: int
    condition: str
```
- **Python class + type hints:** declares fields and types.
- **Pydantic:** validates/parses data into a `WeatherReport` object. If data doesn’t match, validation can fail.

### 2) Attach schema to the agent
```python
agent = Agent(
    name="StructuredWeatherBot",
    model="openai/openrouter/free",
    output_type=WeatherReport,
    instructions="When asked about weather, provide city, temperature, and condition.",
)
```
- **SDK `output_type`:** tells the agent runtime to constrain/expect output matching `WeatherReport`.
- **Agentic effect:** model is pushed to fill the form, not write free-form text.

### 3) Use the typed result
```python
result = await Runner.run(agent, "Give me weather info for Tokyo")
print(result.final_output)          # WeatherReport object
print(result.final_output.city)     # field access
print(result.final_output.temperature)
```
- **SDK:** `result.final_output` is parsed into the model type (not just a plain string).
- **Python:** you can access fields with dot notation like a normal object.

---

## Likely trace

| Step | Where | What happens |
|---:|---|---|
| 1 | **Pydantic/Python** | `WeatherReport` schema is defined. |
| 2 | **SDK** | `Runner.run` sends prompt + structured-output schema to model. |
| 3 | **Model** | Generates values for `city`, `temperature`, `condition` fitting the schema. |
| 4 | **SDK/Pydantic** | Parses/validates response into `WeatherReport`. |
| 5 | **Python** | Code reads typed fields safely. |

## Key takeaway

`output_type` makes agent output **easy for code to consume**. But it enforces **structure, not factual truth** — if the model lacks real data, it may still fill the schema with guessed/placeholder values. Combine structured output with real tools for accuracy.