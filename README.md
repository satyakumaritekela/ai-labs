# ai-labs

My public log of learning AI engineering, coming from 6+ years of full-stack TypeScript, React and Node. I'm starting with Python and moving on to LLM APIs, structured output and tool calling, RAG with evals, agents, and production concerns like FastAPI, observability and deployment. `notes/` holds my topic notes (`notes/topics/`) and daily logs (`notes/daily/`), and `labs/` holds the exercises and small experiments for each phase. Larger projects will live in their own repos, linked from here.

## Run it in the browser

Open the repo on GitHub, then go to **Code → Codespaces → Create codespace on main**. The dev container comes with Python 3.12 and uv, and you run code with `uv run python python-basics/day01.py`.

## Layout

```
ai-labs/
├── PROGRESS.md        # day-by-day checklist
├── notes/
│   ├── resources/     # ai-engineering-guide.md: curated tracks, repos, checkpoints
│   ├── topics/        # python.md, llm-basics.md, rag.md, agents.md …
│   └── daily/         # 2026-12-18.md …
├── python-basics/     # day01.py, day02.py … practice with built-in checks
└── labs/              # 01-csv-cleaner/, 02-job-parser/ …
```
