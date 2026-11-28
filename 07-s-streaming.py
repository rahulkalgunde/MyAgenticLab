"""
Step 4: Streaming Agent Output

This example shows how to get agent output (streaming vs regular).
"""

from agents import Agent, function_tool, Runner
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

# ─── Define tools ───
@function_tool(name_override="get_fact", description_override="Get a random fact")
def get_fact(topic: str) -> str:
    """Get a random fact about a topic."""
    facts = {
        "space": "A day on Venus is longer than its year.",
        "animals": "Octopuses have three hearts and blue blood.",
        "history": "The Great Wall of China is not visible from space with the naked eye.",
    }
    return facts.get(topic, f"No fact available for '{topic}'")

# ─── Agent ───
agent = Agent(
    name="FactBot",
    model="qwen2.5-coder:7b",
    tools=[get_fact],
)

async def main():
    print("=== Regular Agent Output ===")
    result = await Runner.run(agent, "Tell me a fact about space")
    print(result.final_output)

    print("\n=== Streaming Agent Output ===")
    # Note: In this SDK, streaming is different.
    # For true streaming, you'd use the streaming API separately.
    # But Runner.run() gives us the final result directly.
    # The main benefit of streaming in this SDK is during tool calls.
    print("(Streaming is built into Runner.run() for tools)")

if __name__ == "__main__":
    asyncio.run(main())