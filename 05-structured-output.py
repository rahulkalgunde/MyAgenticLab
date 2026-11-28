"""
Agent 5: Structured Output — Using output_type with Pydantic
Concept: Agent returns typed, validated data instead of plain text
"""
from agents import Agent, Runner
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

# Define a structured output model using Pydantic
from pydantic import BaseModel

class WeatherReport(BaseModel):
    city: str
    temperature: int
    condition: str

# Agent that returns structured data
agent = Agent(
    name="StructuredWeatherBot",
    model="openai/openrouter/free",
    output_type=WeatherReport,
    instructions="When asked about weather, provide city, temperature, and condition.",
)

async def main():
    result = await Runner.run(agent, "Give me weather info for Tokyo")
    print("Structured result:", result.final_output)
    print("Type:", type(result.final_output).__name__)
    if hasattr(result.final_output, 'city'):
        print(f"City: {result.final_output.city}")
        print(f"Temp: {result.final_output.temperature}°C")
        print(f"Condition: {result.final_output.condition}")

if __name__ == "__main__":
    asyncio.run(main())