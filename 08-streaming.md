# `08-streaming.py` — Explained

**Source file:** `08-streaming.py`  
**Concept:** **Streaming output** with `Runner.run_streamed()` to receive incremental results.  
**Audience:** Beginners to Python and Agentic AI.

---

## Big picture: who provides what?

| Layer | Provided by | Role |
|---|---|---|
| **Python** | `asyncio`, `async for`, `print`, `time.sleep` | Async iteration, console output, pacing |
| **OpenAI Agents SDK** | `Runner.run_streamed()` | Streams run events/chunks as they arrive |
| **Agentic AI** | Model | Generates story text incrementally |
| **OpenRouter** | LLM service | Produces model output |

---

## Walkthrough

### 1) Agent setup
```python
agent = Agent(
    name="StreamBot",
    model="openai/openrouter/free",
    instructions="I will tell you a story word by word with streaming.",
)
```
- **SDK:** defines the agent.
- **Instructions:** suggest streaming style, but actual streaming behavior comes from using the streaming runner.

### 2) Streaming loop
```python
async for chunk in Runner.run_streamed(agent, "Tell me a story about a cat who loves to read."):
    text = chunk.final_output
    print(text, end="", flush=True)
    time.sleep(0.5)
```
- **Python `async for`:** iterates over asynchronous stream items.
- **SDK `Runner.run_streamed`:** yields incremental run updates/chunks.
- **`chunk.final_output`:** current/final output text available on the chunk (as used in this example).
- **`print(..., end="", flush=True)`:** prints immediately without newline.
- **`time.sleep(0.5)`:** only slows display for demo; not required for streaming.

### 3) `main()`
`main()` calls `Runner.run_streamed(...)` but does not iterate/print chunks. The `stream_story()` function shows the intended streaming consumption pattern.

---

## Likely trace

| Step | Where | What happens |
|---:|---|---|
| 1 | **SDK** | Starts streamed run request to model. |
| 2 | **Model** | Begins generating output. |
| 3 | **SDK** | Emits stream chunks/events over time. |
| 4 | **Python** | `async for` receives chunks and prints them incrementally. |
| 5 | **SDK** | Stream completes; final output is available. |

## Key takeaway

Use **`Runner.run()`** when you only need the final answer. Use **`Runner.run_streamed()`** when you want real-time UX (progressive text, live updates). Streaming is an SDK/runtime feature; the loop you write in Python consumes it.