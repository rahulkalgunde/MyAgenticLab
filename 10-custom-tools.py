"""
Agent 10: Custom Tools — Extending agent with your own functions
Concept: Function tools can read files, call APIs, process data — anything Python can do
"""

from agents import Agent, function_tool, Runner, set_default_openai_client, set_tracing_disabled, ToolContext
from openai import AsyncOpenAI
import asyncio, os
from datetime import datetime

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
# CUSTOM TOOLS — Anything Python can do
# ════════════════════════════════════════════════════════════════════════

@function_tool(name_override="get_datetime", description_override="Get current date and time")
def get_datetime() -> str:
    """Returns the current date and time."""
    return f"Current time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"

@function_tool(name_override="read_session_file", description_override="Read session context file")
def read_session_file(session_id: str = "session_01") -> str:
    """Reads a session file to get past conversation context."""
    try:
        with open(f"sessions/{session_id}.txt", "r") as f:
            content = f.read()
        return f"Session content:\n{content[:500]}..."
    except FileNotFoundError:
        return f"No session file found for '{session_id}'"

@function_tool(name_override="count_words", description_override="Count words in text")
def count_words(text: str) -> int:
    """Counts words in a string."""
    words = text.split()
    return len(words)

# ════════════════════════════════════════════════════════════════════════
# AGENT WITH CUSTOM TOOLS
# ════════════════════════════════════════════════════════════════════════
agent = Agent(
    name="CustomToolBot",
    model="openai/openrouter/free",
    tools=[get_datetime, read_session_file, count_words],
    instructions="You have custom tools that can get time, read session files, and count words. Use them when helpful.",
)

async def main():
    print("=" * 60)
    print("CUSTOM TOOLS TUTORIAL")
    print("=" * 60)
    print("""
Custom Tools:
- Decorate any Python function with @function_tool
- The SDK auto-generates the JSON schema from your function signature
- Tools can read files, call APIs, process data, etc.
- No special SDK extensions needed — just Python
""")
    
    result = await Runner.run(agent, "What is the current time, and what was my last session about?")
    print(f"\nAgent result: {result.final_output}")
    
    # Test word counting
    result2 = await Runner.run(agent, "Count the words in: OpenAI Agents SDK is powerful")
    print(f"Word count result: {result2.final_output}")

if __name__ == "__main__":
    asyncio.run(main())