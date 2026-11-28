"""
Agent 14: Multi-Agent Orchestration — Manager Pattern
Concept: One orchestrator agent coordinates specialized sub-agents
"""

from agents import Agent, Runner, set_default_openai_client, set_tracing_disabled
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
set_tracing_disabled(True)

# ════════════════════════════════════════════════════════════════════════
# SPECIALIZED SUB-AGENTS
# ════════════════════════════════════════════════════════════════════════

greeter = Agent(
    name="GreeterSub",
    model="openai/openrouter/free",
    instructions="You are a friendly greeting specialist. Always greet people warmly.",
)

researcher = Agent(
    name="ResearchSub",
    model="openai/openrouter/free",
    instructions="You are a research expert. Provide concise, factual answers about topics.",
)

analyst = Agent(
    name="AnalystSub",
    model="openai/openrouter/free",
    instructions="You are a data analyst. Analyze numbers and trends carefully.",
)

# ════════════════════════════════════════════════════════════════════════
# ORCHESTRATOR AGENT — Delegates based on task type
# ════════════════════════════════════════════════════════════════════════
orchestrator = Agent(
    name="Orchestrator",
    model="openai/openrouter/free",
    handoffs=[greeter, researcher, analyst],
    instructions=(
        "You are an orchestrator coordinating multiple specialized agents. "
        "When users greet you, delegate to GreeterSub. "
        "When users ask questions or request information, delegate to ResearchSub. "
        "When users provide data for analysis, delegate to AnalystSub."
    ),
)

async def main():
    print("=" * 60)
    print("MULTI-AGENT ORCHESTRATION — MANAGER PATTERN")
    print("=" * 60)
    print("""
Concept:
- One orchestrator delegates tasks to specialized sub-agents
- Each sub-agent has its own expertise and instructions
- No code changes needed in sub-agents
- The orchestrator handles routing and coordination

Architecture:
  User → Orchestrator → {Greeter | Researcher | Analyst}

Key Benefits:
- Specialized agents do their jobs well
- Scalable: add more sub-agents without changing orchestrator logic
- Modular: each sub-agent can evolve independently
""")
    
    # Test 1: Greeting → Greeter
    print("Test 1: Greeting message")
    result1 = await Runner.run(orchestrator, "Hello! Welcome!")
    print(f"  → Delicated to Greeter: {result1.final_output}\n")
    
    # Test 2: Question → Researcher
    print("Test 2: Question")
    result2 = await Runner.run(orchestrator, "What is photosynthesis?")
    print(f"  → Delegated to Research: {result2.final_output}\n")
    
    # Test 3: Data analysis → Analyst
    print("Test 3: Data analysis")
    result3 = await Runner.run(orchestrator, "Analyze these numbers: population growth rates")
    print(f"  → Delegated to Analyst: {result3.final_output}\n")

if __name__ == "__main__":
    asyncio.run(main())