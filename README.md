# MyAgenticLab

A hands-on **Agentic AI learning project** built with Python and the [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/).  
This repo contains small, focused agent examples that demonstrate core agent concepts step by step, with beginner-friendly explanation docs.

## What this project covers

| File | Concept |
|---|---|
| `step01_first_agent.py` | First agent, one tool, `Runner.run` |
| `01-agent-simple.py` | Simple tool-using agent (`@function_tool`) |
| `02-multi-tool.py` | Multi-tool agent (tool selection) |
| `03-instructions.py` | Agent instructions / behavior shaping |
| `03-s-ollama-agent.py` | Early/alternate local Ollama agent example (legacy API style) |
| `03-s-ollama-agent-fixed.py` | Local Ollama agent using current Agents SDK pattern |
| `04-structured-output.py` | Structured output concept (incomplete example; see 05) |
| `05-structured-output.py` | Structured output with Pydantic `output_type` |
| `05-s-openrouter-agent.py` | OpenRouter client setup with OpenAI Agents SDK |
| `06-handoffs.py` | Multi-agent handoffs |
| `06-s-multi-agent.py` | One agent orchestrating multiple tools in sequence |
| `07-guardrails.py` | Input/output/tool guardrails |
| `07-s-streaming.py` | Regular run vs streaming note (see 08 for real streaming) |
| `08-s-guardrails.py` | Simple guardrail class example |
| `08-streaming.py` | Streaming responses with `Runner.run_streamed()` |
| `09-memory.py` | Session/memory pattern (manual save/load) |
| `10-custom-tools.py` | Custom function tools |
| `11-mcp.py` | MCP integration concept demo |
| `12-human-loop.py` | Human-in-the-loop / approval-gate concept |
| `13-sandbox.py` | Sandbox/workspace isolation concept |
| `14-multi-agent-manager.py` | Manager/orchestrator pattern |
| `15-evaluation.py` | Run metadata / tracing-evaluation basics |

## Explanation docs

Each agent script has a matching beginner-friendly Markdown explanation (same base name, `.md`), covering:
- What the script does
- **Python** vs **3rd-party packages** vs **OpenAI Agents SDK** vs **agentic AI concepts**
- Code walkthrough
- Likely step-by-step trace

Examples: `step01_first_agent_explaination.md`, `02-multi-tool.md`, `04-structured-output.md`, `15-evaluation.md`.

## Tech stack

- **Python** 3.10+ (tested with a local Python 3.14 venv)
- **[OpenAI Agents SDK](https://pypi.org/project/openai-agents/)** (`openai-agents`)
- **[OpenAI Python SDK](https://pypi.org/project/openai/)** (`openai`)
- **[python-dotenv](https://pypi.org/project/python-dotenv/)** for local env loading
- **OpenRouter** as the model provider for most examples (`openai/openrouter/free`)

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
Create a `.env` file in the project root (gitignored — **never commit it**):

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
├── step01_first_agent.py
├── 01-agent-simple.py
├── 02-multi-tool.py
├── 03-instructions.py
├── 03-s-ollama-agent.py
├── 03-s-ollama-agent-fixed.py
├── 04-structured-output.py
├── 05-structured-output.py
├── 05-s-openrouter-agent.py
├── 06-handoffs.py
├── 06-s-multi-agent.py
├── 07-guardrails.py
├── 07-s-streaming.py
├── 08-s-guardrails.py
├── 08-streaming.py
├── 09-memory.py
├── 10-custom-tools.py
├── 11-mcp.py
├── 12-human-loop.py
├── 13-sandbox.py
├── 14-multi-agent-manager.py
├── 15-evaluation.py
├── *.md                           # Matching explanation docs
├── .gitignore
├── .pre-commit-config.yaml        # Local secret-scan hook config
├── .secrets.baseline              # detect-secrets baseline
├── LICENSE
├── requirements.txt
└── README.md
```

## Security notes

- **Never commit `.env` or API keys.** `.gitignore` excludes `.env`, `venv/`, and common secret files.
- **Pre-commit secret scanning** is configured with `detect-secrets` (`.pre-commit-config.yaml` + `.secrets.baseline`). Install hooks locally with `pre-commit install`.
- If a key is accidentally committed, **rotate/revoke it immediately** and scrub history if needed.
- Do not put credentials in docs, examples, logs, or session notes.

## Notes

- Most examples are configured for OpenRouter free-tier models (`openai/openrouter/free`) for learning/experimentation.
- Agent/model behavior can vary between runs because LLM outputs are non-deterministic.
- Tracing is disabled in scripts with `set_tracing_disabled(True)` where OpenAI tracing is not configured.
- Some files are intentionally simple teaching demos (e.g., simulated tools, incomplete patterns) and include notes pointing to better versions.

## License

MIT — see [LICENSE](./LICENSE).
