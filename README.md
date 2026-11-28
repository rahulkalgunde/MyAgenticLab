# MyAgenticLab

A hands-on **Agentic AI learning project** built with Python and the [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/).  
This repo contains small, focused teaching agents that demonstrate core agent concepts step by step.

## What this project covers

| # | File | Concept |
|---|------|---------|
| 01 | `step01_first_agent.py` | First agent, one tool, `Runner.run` |
| 02 | `02-multi-tool.py` | Multi-tool agent (tool selection) |
| 03 | `03-instructions.py` | Agent instructions / behavior shaping |
| 05 | `05-structured-output.py` | Structured output with Pydantic |
| 06 | `06-handoffs.py` | Multi-agent handoffs |
| 07 | `07-guardrails.py` | Input/output/tool guardrails |
| 08 | `08-streaming.py` | Streaming responses |
| 09 | `09-memory.py` | Session/memory patterns |
| 10 | `10-custom-tools.py` | Custom function tools |
| 11 | `11-mcp.py` | MCP integration example |
| 12 | `12-human-loop.py` | Human-in-the-loop / approval gates |
| 13 | `13-sandbox.py` | Sandbox/workspace isolation concepts |
| 14 | `14-multi-agent-manager.py` | Manager/orchestrator pattern |
| 15 | `15-evaluation.py` | Tracing/evaluation basics |

Supporting docs:
- `step01_first_agent_explaination.md` — beginner walkthrough of step 01 (Python vs SDK vs agentic concepts)
- `02-multi-tool.md` — walkthrough of multi-tool agent
- Additional `*.md` files alongside agent scripts provide beginner-friendly explanations (Python vs SDK vs agentic concepts)
- `private/` (local only, gitignored) — personal notes, research, and session logs

## Tech stack

- **Python** 3.10+ (project venv currently uses Python 3.14.x)
- **[OpenAI Agents SDK](https://pypi.org/project/openai-agents/)** (`openai-agents`)
- **[OpenAI Python SDK](https://pypi.org/project/openai/)** (`openai`)
- **[python-dotenv](https://pypi.org/project/python-dotenv/)** for local env loading
- **OpenRouter** as the model provider (examples use `openai/openrouter/free`)

## Setup

### 1. Clone the repo
```bash
git clone https://github.com/rahulkalgunde/MyAgenticLab.git
cd MyAgenticLab
```

### 2. Create and activate a virtual environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment variables
Create a `.env` file in the project root (it is gitignored — **never commit it**):

```env
OPENROUTER_API_KEY=<your-openrouter-api-key>
```

Get an API key from [OpenRouter](https://openrouter.ai/).

## Run an agent

With the venv activated:
```bash
python step01_first_agent.py
```

Or run directly with the venv Python:
```bash
./venv/bin/python3 step01_first_agent.py
```

> On Ubuntu/Debian, use `python3` (not `python`) if the `python` command is not installed.

## Project structure

```text
MyAgenticLab/
├── step01_first_agent.py          # Basic agent + tool
├── 02-multi-tool.py               # Multiple tools
├── 03-instructions.py             # Instructions/behavior
├── 05-structured-output.py        # Pydantic structured output
├── 06-handoffs.py                 # Agent handoffs
├── 07-guardrails.py               # Guardrails
├── 08-streaming.py                # Streaming
├── 09-memory.py                   # Memory/session patterns
├── 10-custom-tools.py             # Custom tools
├── 11-mcp.py                      # MCP integration
├── 12-human-loop.py               # Human-in-the-loop
├── 13-sandbox.py                  # Sandbox concepts
├── 14-multi-agent-manager.py      # Orchestrator/manager pattern
├── 15-evaluation.py               # Tracing/evaluation
├── step01_first_agent_explaination.md
├── 02-multi-tool.md
├── ... (agent explanation .md files)
├── private/                       # Local-only notes/research/sessions (gitignored)
├── requirements.txt
├── .env                           # Local secrets (gitignored)
└── README.md
```

## Security notes

- **Never commit `.env` or API keys.** `.gitignore` excludes `.env`, `venv/`, and common secret files.
- If a key is accidentally committed, rotate/revoke it immediately.
- Session/docs files should contain learning notes only — no credentials.

## Notes

- Examples are configured for OpenRouter free-tier models (`openai/openrouter/free`) for learning/experimentation.
- Agent/model behavior can vary between runs because LLM outputs are non-deterministic.
- Tracing can be disabled in scripts with `set_tracing_disabled(True)` from the Agents SDK when OpenAI tracing is not configured.

## License

MIT — see [LICENSE](./LICENSE).
