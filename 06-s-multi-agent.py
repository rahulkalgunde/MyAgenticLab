"""
Step 6: Multi-Agent Orchestration

This example shows how to create agents that work together using Runner.run().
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
@function_tool(name_override="search_wikipedia", description_override="Search for a topic")
def search_wikipedia(topic: str) -> str:
    """Simulate searching Wikipedia for a topic."""
    return f"Search results for '{topic}': This is a simulated Wikipedia search result."

@function_tool(name_override="analyze_text", description_override="Analyze text content")
def analyze_text(text: str) -> str:
    """Simulate text analysis."""
    return f"Analysis of text: '{text[:50]}...' — This is a simulated analysis."

# ─── Define agent ───
agent = Agent(
    name="MultiAgent",
    model="qwen2.5-coder:7b",
    tools=[search_wikipedia, analyze_text],
    instructions="You are a research assistant. Search for information using search_wikipedia, "
    "then analyze the results using analyze_text.",
)

async def main():
    print("=== Processing question: What are the key features of photosynthesis? ===\n")
    result = await Runner.run(
        agent,
        "What are the key features of photosynthesis?"
    )
    print(f"\nFinal result:\n{result.final_output}")

if __name__ == "__main__":
    asyncio.run(main())