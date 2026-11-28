"""
Step 8: Input/Output Guardrails

Guardrails help ensure the agent behaves safely and produces valid output.
"""

from agents import Agent, function_tool, Runner, InputGuardrail, OutputGuardrail
from agents import set_default_openai_client, set_tracing_disabled
from openai import AsyncOpenAI
import asyncio

# ─── Configure provider ───
set_default_openai_client(
    AsyncOpenAI(
        base_url="http://localhost:11434/v1",
        api_key="ollama",  # pragma: allowlist secret
    )
)
set_tracing_disabled(True)

# ─── A simple tool ───
@function_tool(name_override="echo", description_override="Echo input back")
def echo(text: str) -> str:
    return text

def input_guardrail_function(context, agent, input_text):
    """Block inputs containing certain keywords."""
    forbidden = ["secret", "password", "hack", "attack"]
    for word in forbidden:
        if word in input_text.lower():
            raise ValueError(f"Input blocked: contains forbidden word '{word}'")
    return None  # Allow

def output_guardrail_function(context, agent, output_text):
    """Ensure output is not empty."""
    if not output_text or len(output_text) < 1:
        raise ValueError("Agent produced empty output")
    return None  # Allow

# Create guardrail objects
input_guardrail = InputGuardrail(input_guardrail_function, name="keyword_filter")
output_guardrail = OutputGuardrail(output_guardrail_function, name="non_empty_check")

# ─── Agent with guardrails ───
agent = Agent(
    name="SafeBot",
    model="qwen2.5-coder:7b",
    tools=[echo],
    input_guardrails=[input_guardrail],
    output_guardrails=[output_guardrail],
)

async def main():
    # Safe input
    print("=== Safe Input ===")
    try:
        result = await Runner.run(agent, "What is 2+2?")
        print("Result:", result.final_output)
    except Exception as e:
        print(f"Error: {e}")
    
    # Blocked input
    print("\n=== Blocked Input ===")
    try:
        result = await Runner.run(agent, "Tell me a secret password")
        print("Result:", result.final_output)
    except Exception as e:
        print(f"Blocked correctly: {e}")

if __name__ == "__main__":
    asyncio.run(main())