"""
Agent 5: Structured Output Agent — Using output_type
Concept: Agent returns structured data (e.g., Pydantic model)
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

# Define structured output using Pydantic
try:
    from pydantic import BaseModel
except ImportError:
    pass

try:
    from pydantic import BaseModel

    class WeatherReport(BaseModel):
        city: str
        temperature: int
        condition: str

except ImportError:
    class DummyReport:
        pass

agent = Agent(
    name="WeatherBot",
    model="openai/openrouter/free",
    instructions="When asked about weather, provide the city, temperature, and condition.",
)

async def main():
    result = await Runner.run(agent, "Give me weather info for Tokyo")
    print("Agent result:", result.final_output)

if __name__ == "__main__":
    asyncio.run(main())