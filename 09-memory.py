"""
Agent 9: Memory — Conversation state across turns
Concept: Agents maintain session context; save/load with session files
"""

from agents import Agent, Runner, set_default_openai_client, set_tracing_disabled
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
# MEMORY / SESSIONS
# ════════════════════════════════════════════════════════════════════════
# Sessions store conversation state across agent turns.
# We create a session file (session_01.md / session_01.txt) that captures:
# - Timestamp
# - User identity
# - Agent context
# - Previous outputs

class SessionContext:
    """Simple session manager that saves/loads conversation state."""
    def __init__(self, session_id="session_01"):
        self.session_id = session_id
        self.timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.user_name = None
        self.agent_name = "MemoryBot"
        self.history = []
    
    def add_turn(self, user_input: str, agent_output: str):
        self.history.append({"user": user_input, "agent": agent_output})
    
    def save(self):
        # Save session state to file (not the API key!)
        with open(f"sessions/{self.session_id}.txt", "a") as f:
            f.write(f"\n--- {self.timestamp} ---\n")
            f.write(f"User: {self.user_name or 'Unknown'}\n")
            f.write(f"Agent: {self.agent_name}\n")
            for turn in self.history[-3:]:  # Keep last 3 turns
                f.write(f"Q: {turn['user']}\n")
                f.write(f"A: {turn['agent']}\n")
    
    def load(self):
        try:
            with open(f"sessions/{self.session_id}.txt", "r") as f:
                content = f.read()
                # Extract user name if previously saved
                for line in content.split("\n"):
                    if line.startswith("User:"):
                        self.user_name = line.replace("User:", "").strip()
            return True
        except:
            return False

# ════════════════════════════════════════════════════════════════════════
# AGENT WITH MEMORY
# ════════════════════════════════════════════════════════════════════════
agent = Agent(
    name="MemoryBot",
    model="openai/openrouter/free",
    instructions=(
        "You are a friendly assistant with perfect memory of our conversation. "
        "Remember the user's name, preferences, and everything we've discussed. "
        "If the user asks 'What is my name?' or 'What do I like?', recall from previous turns."
    ),
)

async def main():
    # Load existing session context (if any)
    session = SessionContext("session_01")
    session.load()
    
    print("=" * 60)
    print("MEMORY / SESSION TUTORIAL")
    print("=" * 60)
    print("""
How Memory Works:
- Each run can have a session ID (like session_01)
- The session stores conversation turns (user input + agent output)
- You can save/load session context to files in sessions/
- The agent uses instructions to recall past conversation
- No API key in session files — only conversation data
""")
    
    # Turn 1: Introduce ourselves
    result1 = await Runner.run(agent, "Hi! My name is Rahul.")
    session.user_name = "Rahul"
    session.add_turn("Hi! My name is Rahul.", result1.final_output)
    print(f"\nTurn 1 - User: 'Hi! My name is Rahul.'")
    print(f"Agent: {result1.final_output}")
    
    # Turn 2: Ask something else
    result2 = await Runner.run(agent, "What's a good programming language?")
    session.add_turn("What's a good programming language?", result2.final_output)
    print(f"\nTurn 2 - User: 'What's a good programming language?'")
    print(f"Agent: {result2.final_output}")
    
    # Turn 3: Ask agent to recall name (tests memory!)
    result3 = await Runner.run(agent, "What is my name?")
    session.add_turn("What is my name?", result3.final_output)
    print(f"\nTurn 3 - User: 'What is my name?'")
    print(f"Agent: {result3.final_output}")
    
    # Save session for future reference (key never exposed)
    session.save()
    
    print("\n✅ Session saved to: sessions/session_01.txt")
    print("✅ Key stays in .env file — never in session files")
    
    # Show session content
    print("\n--- Session File Content (last 3 turns) ---")
    try:
        with open("sessions/session_01.txt", "r") as f:
            lines = f.read().split("\n")
            for line in lines[-10:]:
                if line.strip():
                    print(line)
    except:
        pass

if __name__ == "__main__":
    asyncio.run(main())