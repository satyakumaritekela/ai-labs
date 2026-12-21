# Progress

Plan: Dec 17 – Feb 21. About 2 hrs on weekdays, 4 hrs on Saturday, light Sunday. If a day slips, move it rather than doubling up.

⭐ = added from the *How to Break Into AI Engineering 2026* guide, full notes in [`notes/resources/ai-engineering-guide.md`](notes/resources/ai-engineering-guide.md) · 🎯 = checkpoint to pass before moving on

> ⭐ **Rules from the guide:** build in a script before any infrastructure · design for varying LLM output · prompts and evals are tied to the model you chose · build on raw APIs before frameworks · **start interviewing in Week 3, don't wait**

## Week 0 · Python foundations, part 1 (Dec 17–20)

- [ ] **Thu Dec 17 · Day 1:** set up and Python basics (tutorial ch. 3–4)
  - [x] Repo `ai-labs` created and README pushed
  - [x] `notes/topics/python.md`: Python vs JavaScript table
  - [x] Dev environment: Codespaces config
  - [ ] Turn on Codespaces GPG verification for `ai-labs`
  - [x] Read tutorial ch. 3–4 and type every example
  - [x] `python-basics/day01.py`: reference solution added, all checks pass
  - [ ] Buy the AI FDE course during a Udemy sale (needed from Week 2)
- [ ] **Fri Dec 18 · Day 2:** data structures (tutorial ch. 5)
  - [x] Read ch. 5: lists, tuples, sets, dicts, comprehensions, looping techniques
  - [x] `python-basics/day02.py`: reference solution added, all checks pass
  - [ ] Do 5 Exercism Python exercises in the browser editor
  - [ ] Rewrite one of your JavaScript `map`/`filter`/`reduce` snippets as a comprehension
  - [ ] Add to `python.md`: list vs tuple vs set vs dict, and 3 comprehension examples
- [ ] **Sat Dec 19 · Day 3:** files, JSON, modules, errors, classes (ch. 6–9)
  - [ ] Read ch. 6–9 and the csv and argparse docs
  - [x] Lab 01 started: `labs/01-csv-cleaner/` with messy `jobs.csv`, working `clean.py`, output `jobs.json`
  - [x] `python.md`: imports, `__name__`, `with open(...)`, json load vs loads
- [ ] **Sun Dec 20 · Day 4:** finish Lab 01 with 5 pytest tests passing. Send 5 job applications

## Week 1 · Python foundations, part 2, and first LLM calls (Dec 21–27)

- [ ] **Mon Dec 21:** type hints, dataclasses, Pydantic. 5 Exercism exercises
- [ ] **Tue Dec 22:** async/await and httpx. Call an LLM through OpenRouter
  - [ ] ⭐ Anthropic or OpenAI API quickstart: call, get a response, then break it on purpose
  - [ ] ⭐ Prompt engineering block, part 1: [DAIR.AI guide](https://www.promptingguide.ai): zero-shot, few-shot, structured outputs
- [ ] **Wed Dec 23:** Lab 02: job-post parser with structured output
  - [ ] ⭐ Use few-shot examples and a Pydantic schema; compare against no examples
- [ ] **Thu Dec 24:** light day: start Namaste AI Season 5
  - [ ] ⭐ Prompt engineering block, part 2: chain-of-thought and ReAct sections of the DAIR.AI guide
- [ ] **Fri Dec 25:** off
- [ ] **Sat Dec 26:** FastAPI first steps. Lab 03: streaming endpoint and a Next.js page
- [ ] **Sun Dec 27:** weekly review. Send 5 applications

## Week 2 · Become an AI engineer, part 1 (Dec 28 – Jan 3)

- [ ] **Mon Dec 28:** FDE W1 D1: first tool-calling agent loop. Rewrite it from memory
- [ ] **Tue Dec 29:** FDE W1 D2: frameworks and the LangChain claims agent
- [ ] **Wed Dec 30:** rebuild the claims agent in your own repo without looking
- [ ] **Thu Dec 31:** light day: re-read your notes
  - [ ] ⭐ [anthropics/courses](https://github.com/anthropics/courses): the tool use course
- [ ] **Fri Jan 1:** off
- [ ] **Sat Jan 2:** FDE W1 D3: Claude Code, AGENTS.md, MCP and Playwright. Read Anthropic's "Building effective agents"
  - [ ] ⭐ Read `src/smolagents/agents.py` in [huggingface/smolagents](https://github.com/huggingface/smolagents) end to end (about 1,000 lines)
- [ ] **Sun Jan 3:** weekly review. Send 5 applications

## Week 3 · Models, harnesses and evals (Jan 4–10)

- [ ] **Mon Jan 4:** FDE W1 D4: open and local models, routing, cost and speed comparison
- [ ] **Tue Jan 5:** FDE W1 D5: harness engineering, Claude Agent SDK, Deep Agents
- [ ] **Wed Jan 6:** Week 1 assignment, part 1
- [ ] **Thu Jan 7:** Week 1 assignment, part 2. Push it with a README
- [ ] **Fri Jan 8:** FDE W2 D1: evals and Langfuse tracing
  - [ ] ⭐ [DeepEval](https://github.com/confident-ai/deepeval) and [RAGAS](https://github.com/explodinggradients/ragas) quickstarts, which feed Lab 04
  - [ ] ⭐ Read Anthropic's evaluation guide (test cases, rubrics, regression tests)
- [ ] ⭐ **Start interviewing this week**: let interviews tell you what to learn next

## ⭐ Later weeks: additions from the guide

- [ ] ⭐ **Lab 05 RAG:** work through [RAG_Techniques](https://github.com/NirDiamant/RAG_Techniques) `all_rag_techniques/` in order: `simple_rag` → `fusion_retrieval` → `semantic_chunking` → `reliable_rag`. Build it without frameworks first. References: [pguso/rag-from-scratch](https://github.com/pguso/rag-from-scratch), [ai-engineering-hub](https://github.com/patchy631/ai-engineering-hub)
- [ ] ⭐ **Lab 07:** [LangChain Academy](https://academy.langchain.com) LangGraph course; [HF agents course](https://github.com/huggingface/agents-course) agentic RAG unit
- [ ] ⭐ **Lab 08:** read the full [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/), then attack Lab 05 with [deepteam](https://github.com/confident-ai/deepteam) or [PyRIT](https://github.com/Azure/PyRIT)
- [ ] ⭐ **Shipping:** Langfuse or Helicone observability, **prompt caching**, latency profiling. References: [anthropic-quickstarts](https://github.com/anthropics/anthropic-quickstarts), [production-agentic-rag-course](https://github.com/jamwithai/production-agentic-rag-course)
- [ ] ⭐ **Lab 10:** one real take-home from [ai-engineering-field-guide](https://github.com/alexeygrigorev/ai-engineering-field-guide)
- [ ] ⭐ **Capstone option:** support ticket router (classify urgency → RAG over docs → draft a reply → eval scores), deployed with a public URL

## Labs

| Lab | Skill | ⭐ Tools from the guide | 🎯 Done when | Status |
|---|---|---|---|---|
| 01 | Python basics: CSV to JSON CLI | none | 5 pytest tests pass | In progress: cleaner works, tests next (Day 4) |
| 02 | LLM calls and structured output | ⭐ DAIR.AI few-shot and structured outputs | Works on 10 real posts; retries on bad JSON | Not started |
| 03 | FastAPI and streaming | none | Runs locally with one command | Not started |
| 04 | Evals | ⭐ DeepEval, RAGAS, Anthropic eval guide | Results table comparing 2 models on accuracy and cost | Not started |
| 05 | RAG | ⭐ RAG_Techniques (simple → fusion → semantic → reliable), pgvector or Qdrant, OpenAI cookbook | ⭐ 🎯 Answers a question needing **2 documents**, grounded; RAGAS on 10 queries with the **worst one diagnosed** (retrieval, generation or chunking) | Not started |
| 06 | MCP server | ⭐ panaversity MCP examples | Claude can call all the tools | Not started |
| 07 | LangGraph human-in-the-loop | ⭐ LangChain Academy, HF agents course | Kill-and-resume demo works; ⭐ 🎯 2 tools + planning step + recovers from a failed tool call | Not started |
| 08 | Security: prompt injection | ⭐ OWASP Top 10 for LLMs, deepteam, PyRIT | Before-and-after pass rate in the README | Not started |
| 09 | FDE decomposition write-ups | none | 3 write-ups | Not started |
| 10 | ⭐ Real take-home | ⭐ ai-engineering-field-guide | One take-home completed with a README | Not started |

## ⏭️ Deferred until after I'm hired (from the guide)

- Track 1 deep dive: [LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch) ch. 3–5, [llm-course](https://github.com/mlabonne/llm-course) LLM Engineer track. 🎯 Explain why Q, K and V exist
- Track 4 inference: vLLM, mini-sglang, LeetCUDA, llm-compressor. 🎯 7B model, batch size 1 vs 32
- MLOps Zoomcamp, Chip Huyen's *AI Engineering*, Stanford CS336, multimodal
