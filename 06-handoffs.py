"""
Agent 6: Multi-Agent Handoffs — Orchestrating specialized agents
Concept: One agent delegates to another based on the task
"""
from agents import Agent, Runner, set_default_openai_client, set_tracing_disabled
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

# ─── Specialized agents ───

# Greeter: handles greetings only
greeter_agent = Agent(
    name="GreeterAgent",
    model="openai/openrouter/free",
    instructions="You are a friendly greeter. Always greet people warmly.",
)

# Researcher: handles information-seeking only  
researcher_agent = Agent(
    name="ResearchAgent",
    model="openai/openrouter/free",
    instructions="You are a research expert. Provide concise factual answers.",
)

# Orchestrator: decides which agent to use
orchestrator_agent = Agent(
    name="OrchestratorAgent",
    model="openai/openrouter/free",
    handoffs=[greeter_agent, researcher_agent],
    instructions=(
        "You are an orchestrator. When users greet someone, handoff to GreeterAgent. "
        "When users ask for information/research, handoff to ResearchAgent. "
        "Start by analyzing what the user needs."
    ),
)

async def main():
    # Test 1: Greeting
    print("=" * 60)
    print("Test 1: Greeting handoff")
    print("=" * 60)
    result = await Runner.run(orchestrator_agent, "Hello! Nice to meet you.")
    print(f"Result: {result.final_output}\n")
    
    # Test 2: Research request
    print("=" * 60)
    print("Test 2: Research handoff")
    print("=" * 60)
    result = await Runner.run(orchestrator_agent, "What are the key features of photosynthesis?")
    print(f"Result: {result.final_output}\n")

if __name__ == "__main__":
    asyncio.run(main())