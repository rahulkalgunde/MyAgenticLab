"""
Step 3: Build your first Agent with Ollama (Local Model)

This is a "Hello World" agent that uses an Ollama model locally.
It asks the model to define a simple Python function and then executes it.
"""

from openai_agents import Agent, Tool
from openai import OpenAI
import asyncio

# ─── Tool 1: A simple search tool (web isn't needed, keeps things local) ───
def get_weather(city: str) -> str:
    """Returns weather info for a city."""
    return f"{city}: Sunny, 28°C — perfect for a walk!"

WeatherTool = Tool(
    name="get_weather",
    description="Get a quick weather forecast for any city.",
    function=get_weather,
)

# ─── Tool 2: A calculator tool ───
def add(a: int, b: int) -> int:
    """Add two numbers together."""
    return a + b

CalcTool = Tool(
    name="add",
    description="Add two integers.",
    function=add,
)

# ─── Define the agent ───
agent = Agent(
    name="HelperBot",
    model="ollama/llama3.2:3b",  # local Ollama model
    base_url="http://localhost:11434/v1",  # Ollama REST API endpoint
    tools=[WeatherTool, CalcTool],
)

# ══════════════════════════════════════════════════════════════════════
# Run the agent with a custom prompt
# ══════════════════════════════════════════════════════════════════════
async def main():
    result = await agent.run("Write a Python function that takes two numbers and returns their sum. Then call it with (3, 5).")
    print("\n" + "="*60)
    print("AGENT OUTPUT:")
    print("="*60)
    print(result.text)

if __name__ == "__main__":
    asyncio.run(main())
