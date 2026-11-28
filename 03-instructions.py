"""
Agent 4: Instructions Agent — Using system instructions
Concept: Instructions guide agent behavior before it acts
"""
from agents import Agent, function_tool, Runner
from agents import set_default_openai_client, set_tracing_disabled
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
    default_headers={"HTTP-Referer":"https://github.com/rahul/MyAgenticLab","X-OpenRouter-Title":"MyAgenticLab"},
))
set_tracing_disabled(True)

@function_tool(name_override="say_hello", description_override="Say hello")
def say_hello(name: str) -> str:
    return f"Hello, {name}! Star"

agent = Agent(
    name="FriendlyBot",
    model="openai/openrouter/free",
    tools=[say_hello],
    instructions=(
        "You are an enthusiastic, cheerful assistant. "
        "Always use emojis. Greet people warmly. "
        "If someone asks a question, answer it with excitement!"
    ),
)

async def main():
    result = await Runner.run(agent, "Say hello to Rahul and explain in detail who you are and what you can do for me.")
    print("Agent result:", result.final_output)

if __name__ == "__main__":
    asyncio.run(main())