# `08-s-guardrails.py` — Explained

**Source file:** `08-s-guardrails.py`  
**Concept:** Simple **input/output guardrails** using SDK guardrail classes.  
**Audience:** Beginners to Python and Agentic AI.

---

## Big picture: who provides what?

| Layer | Provided by | Role |
|---|---|---|
| **Python** | Functions, exceptions, try/except | Validation logic and error handling |
| **Agents SDK** | `InputGuardrail`, `OutputGuardrail`, `Agent`, `Runner.run` | Runs guardrails at the right points in the agent lifecycle |
| **Agentic AI** | Model | Generates response if guardrails allow it |
| **Ollama/OpenAI client** | Backend connection | Runs local model |

---

## Walkthrough

### 1) Guardrail functions
```python
def input_guardrail_function(context, agent, input_text):
    forbidden = ["secret", "password", "hack", "attack"]
    for word in forbidden:
        if word in input_text.lower():
            raise ValueError(f"Input blocked: ...")
    return None  # Allow
```
- **Python logic:** checks for forbidden keywords.
- **SDK behavior:** used as guardrail function; raising/triggering behavior depends on SDK guardrail type and integration. Here it raises `ValueError` to block.

Output guardrail checks for empty output.

### 2) Wrap into SDK guardrail objects
```python
input_guardrail = InputGuardrail(input_guardrail_function, name="keyword_filter")
output_guardrail = OutputGuardrail(output_guardrail_function, name="non_empty_check")
```
- **SDK:** these objects plug into the agent.

### 3) Attach to agent
```python
agent = Agent(..., input_guardrails=[input_guardrail], output_guardrails=[output_guardrail])
```
- **Agentic safety:** model can only proceed if checks pass.

### 4) Tests
The script tries a safe input and a blocked input, catching exceptions.

## Key takeaway

Guardrails separate **policy/safety checks** from the model’s creative generation. Python expresses the rule; the SDK enforces it at input/output boundaries. (Compare with `07-guardrails.py`, which uses `GuardrailFunctionOutput(tripwire_triggered=...)` style.)