"""
Step 3: Build your first Agent with Ollama (Local Model)

Uses the correct OpenAI Agents SDK approach with the existing ollama container.
"""

from agents import Agent, function_tool, Runner
from agents import set_default_openai_client, set_tracing_disabled
from openai import AsyncOpenAI
import asyncio

# ─── Configure provider ───
set_default_openai_client(
    AsyncOpenAI(
        base_url="http://localhost:11434/v1",  # Ollama REST endpoint
        api_key="ollama",  # pragma: allowlist secret  # Dummy key (Ollama ignores it)
    )
)
set_tracing_disabled(True)

# ─── Tool 1 ───
@function_tool(name_override="get_weather", description_override="Get weather for a city.")
def get_weather(city: str) -> str:
    return f"{city}: Sunny, 28°C — perfect for a walk!"

# ─── Tool 2 ───
@function_tool(name_override="add", description_override="Add two numbers.")
def add(a: int, b: int) -> int:
    return a + b

# ─── Agent ───
agent = Agent(
    name="HelperBot",
    model="qwen2.5-coder:7b",  # Using a lightweight model from the container
    tools=[get_weather, add],
)

async def main():
    # Note: Ollama is running in the DataEngineeringCopilot project
    # This agent will connect to it at localhost:11434
    result = await Runner.run(agent, "What's the weather in Tokyo?")
    print("\n" + "="*60)
    print("AGENT OUTPUT:")
    print("="*60)
    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())