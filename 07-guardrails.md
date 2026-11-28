# `07-guardrails.py` — Explained

**Source file:** `07-guardrails.py`  
**Concept:** **Guardrails** validate inputs, outputs, or tool arguments and can block unsafe/invalid runs.  
**Audience:** Beginners to Python and Agentic AI.

---

## Big picture: who provides what?

| Layer | Provided by | Role |
|---|---|---|
| **Python** | Language + `asyncio` | Functions, string checks, try/except, async tests |
| **Agents SDK** | `agents` | `InputGuardrail`, `GuardrailFunctionOutput`, `output_guardrails`, `tool_input_guardrails`, `Runner.run` |
| **Agentic AI** | Model | Tries to solve task; guardrails constrain what’s allowed |
| **OpenRouter** | LLM service | Generates responses/tool calls |

---

## Guardrail types shown

### 1) Input guardrail (before agent runs)
```python
async def math_only_guardrail(ctx, agent, input_data):
    is_math = any(kw in str(input_data).lower() for kw in ["add","plus",...])
    return GuardrailFunctionOutput(
        output_info="...",
        tripwire_triggered=not is_math
    )
```
- **Python:** simple keyword check.
- **SDK:** `InputGuardrail(guardrail_function=...)` runs before the main agent logic. If `tripwire_triggered=True`, the run is blocked.

### 2) Output guardrail (after agent produces output)
Checks final output; blocks if negative number detected. Useful for enforcing response rules.

### 3) Tool input guardrail (before tool executes)
`no_zero_guardrail(ctx, agent, tool_name, tool_args)` checks tool arguments and blocks when `"0"` appears.

## Agents in the file
- `MathOnlyBot` — input guardrail only.
- `PositiveMathBot` — output guardrail only.
- `NoZeroBot` — tool input guardrail only.
- `StrictMathBot` — all three combined.

## Test harness
`test_agent()` runs `Runner.run(...)` inside `try/except` and prints `SUCCESS` or `BLOCKED`. This is plain **Python** error handling around the **SDK** run.

---

## Likely traces

| Case | What happens |
|---|---|
| “What is 5 + 3?” to MathOnlyBot | Input passes (math keyword) → model/tool runs → returns result. |
| “Capital of France?” to MathOnlyBot | Input guardrail trips → run blocked before normal answer. |
| “5 - 10” to PositiveMathBot | Agent may compute/answer negative → output guardrail trips. |
| “5 + 0” to NoZeroBot | Model proposes `add` with 0 → tool-input guardrail trips before tool execution. |

## Key takeaway

Guardrails are **safety/validation checks around the agent loop**. Python implements the check logic; the Agents SDK decides when to run it (input, output, tool input) and can stop the run when `tripwire_triggered=True`. Good guardrails make agent behavior more predictable and safe.