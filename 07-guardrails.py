"""
Agent 7: Guardrails — Input/Output Validation
Concept: Validate agent inputs and outputs before/after execution
"""

from agents import Agent, Runner, function_tool, set_default_openai_client
from agents import InputGuardrail, GuardrailFunctionOutput, set_tracing_disabled
from openai import AsyncOpenAI
import asyncio, os
try:
    from dotenv import load_dotenv
    load_dotenv()
except:
    pass

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
if not OPENROUTER_API_KEY:
    raise ValueError("OPENROUTER_API_KEY missing")

set_default_openai_client(AsyncOpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=OPENROUTER_API_KEY,
    default_headers={
        "HTTP-Referer": "https://github.com/rahul/MyAgenticLab",
        "X-OpenRouter-Title": "MyAgenticLab"
    },
))

# Disable tracing for cleaner output
set_tracing_disabled(True)

# ════════════════════════════════════════════════════════════════════════
# TOOLS
# ════════════════════════════════════════════════════════════════════════
@function_tool(name_override="add", description_override="Add two numbers")
def add(a: int, b: int) -> int:
    """Adds two integers."""
    return a + b

@function_tool(name_override="multiply", description_override="Multiply two numbers")
def multiply(a: int, b: int) -> int:
    """Multiplies two integers."""
    return a * b

# ════════════════════════════════════════════════════════════════════════
# INPUT GUARDRAIL — Runs BEFORE agent, can block the run
# ════════════════════════════════════════════════════════════════════════
async def math_only_guardrail(ctx, agent, input_data):
    """
    Only allow math-related questions.
    Returns GuardrailFunctionOutput with tripwire_triggered=True to block.
    """
    user_text = str(input_data).lower()
    
    # Check if user is asking about math
    math_keywords = ["add", "plus", "sum", "multiply", "times", "product", 
                     "calculate", "math", "number", "digit"]
    
    is_math = any(kw in user_text for kw in math_keywords)
    
    return GuardrailFunctionOutput(
        output_info=f"Input validation: {'math' if is_math else 'non-math'} question detected",
        tripwire_triggered=not is_math  # Block if NOT math
    )

# ════════════════════════════════════════════════════════════════════════
# OUTPUT GUARDRAIL — Runs AFTER agent, validates final output
# ════════════════════════════════════════════════════════════════════════
async def positive_output_guardrail(ctx, agent, output):
    """
    Ensure the result is a positive number.
    """
    output_text = str(output).lower()
    
    # Check if output contains negative numbers
    has_negative = "-" in output_text and any(c.isdigit() for c in output_text)
    
    return GuardrailFunctionOutput(
        output_info=f"Output validation: {'positive' if not has_negative else 'negative'} result",
        tripwire_triggered=has_negative  # Block if negative
    )

# ════════════════════════════════════════════════════════════════════════
# TOOL INPUT GUARDRAIL — Validates TOOL ARGUMENTS before execution
# ════════════════════════════════════════════════════════════════════════
async def no_zero_guardrail(ctx, agent, tool_name, tool_args):
    """
    Block tool calls with zero as an argument.
    """
    args_str = str(tool_args)
    has_zero = "0" in args_str
    
    return GuardrailFunctionOutput(
        output_info=f"Tool validation: {'zero detected' if has_zero else 'no zero'}",
        tripwire_triggered=has_zero  # Block if zero used
    )

# ════════════════════════════════════════════════════════════════════════
# AGENTS WITH GUARDRAILS
# ════════════════════════════════════════════════════════════════════════

# Agent 1: Input Guardrail only
input_guarded_agent = Agent(
    name="MathOnlyBot",
    model="openai/openrouter/free",
    tools=[add, multiply],
    instructions="You are a math assistant. Only answer math questions using your tools.",
    input_guardrails=[InputGuardrail(guardrail_function=math_only_guardrail)],
)

# Agent 2: Output Guardrail only
output_guarded_agent = Agent(
    name="PositiveMathBot",
    model="openai/openrouter/free",
    tools=[add, multiply],
    instructions="You are a math assistant. Only provide positive results.",
    output_guardrails=[positive_output_guardrail],
)

# Agent 3: Tool Input Guardrail only
tool_guarded_agent = Agent(
    name="NoZeroBot",
    model="openai/openrouter/free",
    tools=[add, multiply],
    instructions="You are a math assistant. Never use zero in calculations.",
    tool_input_guardrails=[no_zero_guardrail],
)

# Agent 4: All guardrails combined
full_guarded_agent = Agent(
    name="StrictMathBot",
    model="openai/openrouter/free",
    tools=[add, multiply],
    instructions="You are a strict math assistant. Math only, positive results, no zeros.",
    input_guardrails=[InputGuardrail(guardrail_function=math_only_guardrail)],
    output_guardrails=[positive_output_guardrail],
    tool_input_guardrails=[no_zero_guardrail],
)

async def test_agent(name, agent, user_input):
    """Helper to run agent and catch guardrail trips."""
    print(f"\n{'='*60}")
    print(f"Testing: {name}")
    print(f"Input: {user_input}")
    print("="*60)
    
    try:
        result = await Runner.run(agent, user_input)
        print(f"✅ SUCCESS: {result.final_output}")
    except Exception as e:
        print(f"🚫 BLOCKED: {type(e).__name__}: {e}")

async def main():
    print("=" * 60)
    print("GUARDRAILS TUTORIAL")
    print("=" * 60)
    print("""
Guardrails are validation layers that run at different stages:
1. INPUT GUARDRAIL   → Before agent runs (validates user input)
2. OUTPUT GUARDRAIL  → After agent runs (validates final output)
3. TOOL INPUT GUARDRAIL → Before tool executes (validates tool args)

Each guardrail returns GuardrailFunctionOutput with:
- output_info: info for tracing/logging
- tripwire_triggered: True = BLOCK the run
""")
    
    # Test 1: Input Guardrail (math only)
    await test_agent("Input Guardrail (Math Only)", input_guarded_agent, "What is 5 + 3?")
    await test_agent("Input Guardrail (Math Only)", input_guarded_agent, "What is the capital of France?")
    
    # Test 2: Output Guardrail (positive only)
    await test_agent("Output Guardrail (Positive Only)", output_guarded_agent, "What is 10 - 3?")
    await test_agent("Output Guardrail (Positive Only)", output_guarded_agent, "What is 5 - 10?")
    
    # Test 3: Tool Input Guardrail (no zero)
    await test_agent("Tool Guardrail (No Zero)", tool_guarded_agent, "What is 7 + 3?")
    await test_agent("Tool Guardrail (No Zero)", tool_guarded_agent, "What is 5 + 0?")
    
    # Test 4: All guardrails
    await test_agent("Full Guardrails", full_guarded_agent, "What is 4 + 6?")
    await test_agent("Full Guardrails", full_guarded_agent, "What is the weather?")
    await test_agent("Full Guardrails", full_guarded_agent, "What is 5 * 0?")

if __name__ == "__main__":
    asyncio.run(main())