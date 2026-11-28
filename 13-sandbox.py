"""
Agent 13: Sandbox Workspace — Isolated Agent Environment
Concept: Agents run inside isolated workspaces with limited access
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
set_tracing_disabled(True)

# ════════════════════════════════════════════════════════════════════════
# SANDBOX-AWARE TOOLS
# ════════════════════════════════════════════════════════════════════════
@function_tool(name_override="read_workspace_file", description_override="Read a file from sandbox workspace")
def read_workspace_file(filepath: str) -> str:
    """Reads a file within the sandbox workspace only."""
    try:
        # In a real sandbox, you'd restrict to workspace path
        with open(filepath, "r") as f:
            return f"Contents of {filepath}:\n{f.read()[:200]}..."
    except FileNotFoundError:
        return f"File not found: {filepath}"

@function_tool(name_override="list_workspace", description_override="List sandbox workspace contents")
def list_workspace(path: str = ".") -> str:
    """Lists files in the sandbox workspace."""
    import os
    try:
        items = os.listdir(path)[:10]  # Limit for demo
        return f"Workspace contents: {', '.join(items)}"
    except Exception as e:
        return f"Error: {e}"

# ════════════════════════════════════════════════════════════════════════
# SANDBOX AGENT
# ════════════════════════════════════════════════════════════════════════
agent = Agent(
    name="SandboxBot",
    model="openai/openrouter/free",
    tools=[read_workspace_file, list_workspace],
    instructions=(
        "You work inside an isolated sandbox workspace. "
        "You can only read files listed in your workspace tools. "
        "You cannot access anything outside your sandbox."
    ),
)

async def main():
    print("=" * 60)
    print("SANDBOX WORKSPACE — ISOLATED AGENT ENVIRONMENT")
    print("=" * 60)
    print("""
Concept:
- Agents run inside an isolated sandbox environment
- Tools can only access permitted files/resources
- Provides security: agent cannot modify system files outside workspace
- Each sandbox gets its own workspace manifest (files, permissions)

This demo:
- Shows sandbox-aware tools (read_workspace_file, list_workspace)
- Agent instructions restrict to sandbox only
- Production uses: Sandbox agents with manifest-defined permissions
""")
    
    result = await Runner.run(agent, "List the workspace contents and read session_01.txt")
    print(f"\nAgent response: {result.final_output}")

if __name__ == "__main__":
    asyncio.run(main())