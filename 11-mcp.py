"""
Agent 11: MCP Servers — Model Context Protocol integration
Concept: Connect agents to external tools/services via MCP (Model Context Protocol)
"""

from agents import Agent, Runner, set_default_openai_client, set_tracing_disabled, HostedMCPTool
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
# MCP (MODEL CONTEXT PROTOCOL)
# ════════════════════════════════════════════════════════════════════════
# MCP lets agents call tools hosted on external servers (not just local functions).
# The SDK provides HostedMCPTool to connect to MCP servers.
#
# Examples of MCP servers:
# - File system access (read/write files)
# - Database queries
# - Web search
# - GitHub operations
# - Custom services you build
#
# In this example, we show the structure. To use a real MCP server,
# you would run: mcp serve <server> or connect to a hosted MCP endpoint.
#
# Note: This agent uses a placeholder MCP tool. To actually run it,
# you need an MCP server running and the HostedMCPTool configured
# with the correct server URL and tool name.

# Placeholder - in reality you would configure a real MCP server
# mcp_file_search = HostedMCPTool(
#     name="search_files",
#     description="Search for files in the workspace",
#     server="file-search",  # This would be an MCP server name
# )

# For demo, we'll use a local function tool that simulates MCP behavior
# but shows the pattern you would use.

agent = Agent(
    name="MCPBot",
    model="openai/openrouter/free",
    instructions=(
        "You are an agent that can connect to MCP (Model Context Protocol) servers. "
        "MCP lets you call tools hosted on external servers. "
        "When asked to search files, use the file search tool if available."
    ),
)

async def main():
    print("=" * 60)
    print("MCP (MODEL CONTEXT PROTOCOL) TUTORIAL")
    print("=" * 60)
    print("""
MCP Overview:
- Standard protocol for agents to call external tools/services
- Tools run on separate servers (not in your process)
- You configure HostedMCPTool with server name and tool name
- The SDK handles communication automatically

To use a real MCP server:
1. Start an MCP server:  mcp serve file-search  (or your custom server)
2. Configure HostedMCPTool with server name
3. Agent can now call those tools

Common MCP Servers:
- file-search: Search files in workspace
- github: GitHub operations (issues, PRs, repos)
- postgres: SQL database queries
- browser: Web browsing and scraping

Note: This demo uses a placeholder. Real usage requires
an actual MCP server running on localhost or remote.
""")
    
    result = await Runner.run(agent, "What is MCP and how do I use it?")
    print(f"\nAgent explanation: {result.final_output}")

if __name__ == "__main__":
    asyncio.run(main())