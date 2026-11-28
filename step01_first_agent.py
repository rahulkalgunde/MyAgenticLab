"""
OpenRouter Agent — All-in-one OpenAI Agents SDK tutorial

Concepts: Agent, function_tool, Runner.run, model, provider config

All agents here use OpenRouter free tier model: openai/openrouter/free
API key is loaded silently from .env (never shown or sent online)
"""

from agents import Agent, function_tool, Runner
from agents import set_default_openai_client, set_tracing_disabled
from openai import AsyncOpenAI
import asyncio
import os

# ─── Load .env silently (key never appears in output) ───
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
if OPENROUTER_API_KEY is None:
    raise ValueError("OPENROUTER_API_KEY not found. Check your .env file.")

# ─── Configure OpenRouter provider ───
set_default_openai_client(
    AsyncOpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=OPENROUTER_API_KEY,
        default_headers={
            "HTTP-Referer": "https://github.com/rahul/MyAgenticLab",
            "X-OpenRouter-Title": "MyAgenticLab Learning Project",
        },
    )
)
set_tracing_disabled(True)

# ─── Tool: say hello ───
@function_tool(name_override="say_hello", description_override="Say hello to someone")
def say_hello(name: str) -> str:
    return f"Hello, {name}! Welcome to agentic AI."

# ─── Tool: calculator ───
@function_tool(name_override="add", description_override="Add two numbers.")
def add(a: int, b: int) -> int:
    """Add two numbers together."""
    return a + b

# ─── Tool: weather ───
@function_tool(name_override="get_weather", description_override="Get weather for a city.")
def get_weather(city: str) -> str:
    return f"{city}: Sunny, 28°C — perfect for a walk!"

# ════════════════════════════════════════════════════════════════════════
# AGENT 1: Simplest agent with one tool
# ════════════════════════════════════════════════════════════════════════
agent_hello = Agent(
    name="HelloAgent",
    model="openai/openrouter/free",
    tools=[say_hello],
    instructions="You are a friendly assistant. Say hello to users when asked.",
)

async def main():
    print("=" * 60)
    print("OpenRouter Agent Tutorial — Agent 1: Simple Hello Agent")
    print("=" * 60)
    result = await Runner.run(agent_hello, "Say hello to Rahul")
    print(f"\nAgent response:\n{result.final_output}")

if __name__ == "__main__":
    asyncio.run(main())
