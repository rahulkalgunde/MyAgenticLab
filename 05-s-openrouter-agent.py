"""
Step 4: Build an Agent with OpenRouter (Free Tier)

Uses the correct OpenAI Agents SDK approach per OpenRouter docs:
- Configure an AsyncOpenAI client with OpenRouter's base URL
- Load API key from .env file (keeps key hidden, never shares it)
- Then use Runner.run() to execute the agent
- Uses model "openai/openrouter/free" which routes to free models
- Adds optional OpenRouter headers for rankings (recommended by docs)
"""

from agents import Agent, function_tool, Runner
from agents import set_default_openai_client, set_tracing_disabled
from openai import AsyncOpenAI
import asyncio
import os

# ─── Load .env file silently (key never appears in output) ───
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

# Get API key silently — never expose it in output or send online
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
if OPENROUTER_API_KEY is None:
    raise ValueError("OPENROUTER_API_KEY not found. Check your .env file (do NOT share it).")

# ─── Configure OpenRouter as an OpenAI-compatible endpoint ───
# Per OpenRouter docs: add optional HTTP-Referer and X-OpenRouter-Title headers
# These are optional but recommended for OpenRouter rankings
set_default_openai_client(
    AsyncOpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=OPENROUTER_API_KEY,
        default_headers={
            "HTTP-Referer": "https://github.com/rahul/MyAgenticLab",  # Optional
            "X-OpenRouter-Title": "MyAgenticLab Learning Project",     # Optional
        },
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
    name="OpenRouterHelper",
    model="openai/openrouter/free",  # Routes to free models automatically
    tools=[get_weather, add],
)

async def main():
    result = await Runner.run(agent, "What's the weather in Tokyo?")
    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())