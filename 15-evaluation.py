"""
Agent 15: Evaluation & Tracing — Debugging Agent Behavior
Concept: Use built-in tracing to debug and evaluate agent runs
"""

from agents import Agent, Runner, function_tool, set_default_openai_client, set_tracing_disabled
from openai import AsyncOpenAI
import asyncio, os

# Load .env silently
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
    default_headers={
        "HTTP-Referer": "https://github.com/rahul/MyAgenticLab",
        "X-OpenRouter-Title": "MyAgenticLab"
    },
))
# Tracing disabled for OpenRouter setup (no OpenAI tracing key configured).
# To enable tracing for OpenAI: remove this line and configure tracing.
set_tracing_disabled(True)

# ════════════════════════════════════════════════════════════════════════
# TRACING DEMONSTRATION
# ════════════════════════════════════════════════════════════════════════
# Tracing is enabled by default and captures:
# - Model calls (input/output)
# - Tool calls (arguments/results)
# - Handoffs
# - Guardrail results
# - Errors
#
# You can view traces at: https://platform.openai.com/traces
# (Requires OpenAI API key for tracing — OpenRouter tracing is limited)

@function_tool(name_override="get_weather", description_override="Get weather for a city")
def get_weather(city: str) -> str:
    return f"{city}: Sunny, 25°C"

@function_tool(name_override="add", description_override="Add two numbers")
def add(a: int, b: int) -> int:
    return a + b

agent = Agent(
    name="TraceBot",
    model="openai/openrouter/free",
    tools=[get_weather, add],
    instructions="You are a helpful assistant with tools. Use them when needed.",
)

async def main():
    print("=" * 60)
    print("EVALUATION & TRACING — DEBUGGING AGENT RUNS")
    print("=" * 60)
    print("""
Concept:
- The SDK includes built-in tracing for every run
- Traces show: model calls, tool invocations, handoffs, errors
- Use for: debugging, evaluation, monitoring, optimization

Trace Data Captured:
- Input/Output tokens
- Tool calls with arguments and results
- Latency per step
- Error details
- Handoff chain

Note: Full tracing requires OpenAI API key.
With OpenRouter, tracing shows as "401" warnings but runs work.
""")
    
    result = await Runner.run(agent, "What's the weather in Tokyo? Also, what is 15 + 27?")
    print(f"\nResult: {result.final_output}")
    
    # Show run metadata
    print(f"\n--- Run Metadata ---")
    print(f"Total turns: {len(result.new_items)}")
    print(f"Tools used: {[item.type for item in result.new_items if 'tool' in item.type.lower()]}")
    print(f"Last agent: {result.last_agent.name}")

if __name__ == "__main__":
    asyncio.run(main())