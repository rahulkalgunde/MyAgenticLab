"""
Agent 2: Tool Agent — using function_tool decorator
Concept: Tools are just decorated Python functions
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

@function_tool(name_override="add", description_override="Add two integers")
def add(a: int, b: int) -> int:
    """Adds two integers."""
    return a + b

agent = Agent(
    name="ToolBot",
    model="openai/openrouter/free",
    tools=[add],
    instructions="You are a math assistant. Use the add tool when asked to calculate.",
)

async def main():
    result = await Runner.run(agent, "What is 3 plus 5?")
    print("Agent result:", result.final_output)

if __name__ == "__main__":
    asyncio.run(main())