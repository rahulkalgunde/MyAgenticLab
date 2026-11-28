"""
Agent 3: Multi-Tool Agent — Agent with multiple tools
Concept: Agent can use any of its tools depending on the task
"""
from agents import Agent, function_tool, Runner
from agents import set_default_openai_client, set_tracing_disabled
from openai import AsyncOpenAI
import asyncio, os
try:
    from dotenv import load_dotenv
    load_dotenv()
except: pass

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
if not OPENROUTER_API_KEY: raise ValueError("OPENROUTER_API_KEY missing")

set_default_openai_client(AsyncOpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=OPENROUTER_API_KEY,
    default_headers={"HTTP-Referer":"https://github.com/rahul/MyAgenticLab","X-OpenRouter-Title":"MyAgenticLab"},
))
set_tracing_disabled(True)

@function_tool(name_override="get_weather", description_override="Get weather for a city.")
def get_weather(city: str) -> str:
    return f"{city}: Sunny, 28°C"

@function_tool(name_override="add", description_override="Add two numbers")
def add(a: int, b: int) -> int:
    return a + b

agent = Agent(
    name="MultiToolBot",
    model="openai/openrouter/free",
    tools=[get_weather, add],
    instructions="You are a helpful assistant. You have two tools: get_weather (for city weather) and add (for math). Use the right tool for the task.",
)

async def main():
    result = await Runner.run(agent, "What is the weather in Tokyo? and what's 7 + 3?")
    print("Agent result:", result.final_output)

if __name__ == "__main__":
    asyncio.run(main())