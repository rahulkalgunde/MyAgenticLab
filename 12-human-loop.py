"""
Agent 12: Human-in-the-Loop — Approval Gates
Concept: Agents pause and ask for human approval before sensitive actions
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
# APPROVAL-GATED TOOL
# ════════════════════════════════════════════════════════════════════════
# This tool requires approval before it runs.
# When needs_approval=True, the agent pauses and waits for approval.
# In production, you would provide an on_approval callback.

@function_tool(name_override="delete_file", description_override="Delete a file from workspace")
def delete_file(filename: str) -> str:
    """Deletes a file. This is a destructive operation."""
    return f"File '{filename}' deleted successfully."

# ════════════════════════════════════════════════════════════════════════
# AGENT WITH APPROVAL GATE
# ════════════════════════════════════════════════════════════════════════
agent = Agent(
    name="ApprovalBot",
    model="openai/openrouter/free",
    instructions="You manage workspace files. When deleting, you must ask for approval first.",
    # Note: For full approval, you set needs_approval on the tool or agent level
)

async def main():
    print("=" * 60)
    print("HUMAN-IN-THE-LOOP / APPROVAL GATES")
    print("=" * 60)
    print("""
Concept:
- Sensitive actions (delete, modify, send) should require human approval
- The agent pauses before executing the action
- Human reviews and approves/rejects
- Agent continues only after approval

In this demo:
- We show the concept with instructions mentioning approval
- For full implementation: use needs_approval=True on Tool or Agent
- The SDK supports RunState for pause/resume workflows
""")
    
    result = await Runner.run(agent, "Can you delete the file called 'old_report.txt'?")
    print(f"\nAgent response: {result.final_output}")
    print("(In a full implementation, the agent would pause here for approval.)")

if __name__ == "__main__":
    asyncio.run(main())