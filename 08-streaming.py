"""
Agent 8: Streaming — Real-time output generation
Concept: Use Runner.run_streamed() to get incremental output as it's generated
"""

from agents import Agent, Runner, set_default_openai_client
from agents import set_tracing_disabled
from openai import AsyncOpenAI
import asyncio, os, time

# Load .env silently (key never exposed)
try:
    from dotenv import load_dotenv
    load_dotenv()
except:
    pass

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
if not OPENROUTER_API_KEY:
    raise ValueError("OPENROUTER_API_KEY missing")

# Configure OpenAI client with OpenRouter
set_default_openai_client(AsyncOpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=OPENROUTER_API_KEY,
    default_headers={
        "HTTP-Referer": "https://github.com/rahul/MyAgenticLab",
        "X-OpenRouter-Title": "MyAgenticLab"
    },
))

# Disable tracing for cleaner output
set_tracing_disabled(True)

# Create agent with streaming-friendly instructions
agent = Agent(
    name="StreamBot",
    model="openai/openrouter/free",
    instructions="I will tell you a story word by word with streaming.",
)

async def stream_story():
    """Stream a story about a cat in real-time."""
    print("=" * 60)
    print("STREAMING STORY: 'The Cat Who Loved to Read'")
    print("=" * 60)
    
    # Stream the story in chunks
    async for chunk in Runner.run_streamed(agent, "Tell me a story about a cat who loves to read."):
        # Each chunk contains a piece of the output
        text = chunk.final_output
        print(text, end="", flush=True)  # print without newline
        time.sleep(0.5)  # simulate reading speed
    
    print("\n\nStory complete!")

async def main():
    await Runner.run_streamed(agent, "Tell me a story about a cat who loves to read.")

if __name__ == "__main__":
    asyncio.run(main())