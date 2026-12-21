# Progress

Plan: Dec 17 – Feb 21. About 2 hrs on weekdays, 4 hrs on Saturday, light Sunday. If a day slips, move it rather than doubling up.

⭐ = added from the *How to Break Into AI Engineering 2026* guide, full notes in [`notes/resources/ai-engineering-guide.md`](notes/resources/ai-engineering-guide.md) · 🔷 = added from the BuildLifeandAI 12-week roadmap, notes in [`notes/resources/buildlifeandai-roadmap.md`](notes/resources/buildlifeandai-roadmap.md) · 🎯 = checkpoint to pass before moving on

> ⭐ **Rules from the guide:** build in a script before any infrastructure · design for varying LLM output · prompts and evals are tied to the model you chose · build on raw APIs before frameworks · **start interviewing in Week 3, don't wait**
>
> Mirrors the plan doc [AI Engineer and FDE learning plan](https://claude.ai/artifact/UbWxQUhHoAjqT6kKJVcotM); guide additions are highlighted green there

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

- [ ] **Mon Dec 21:** type hints, dataclasses, Pydantic models. 5 Exercism exercises
- [ ] **Tue Dec 22:** async/await and httpx. Call an LLM through OpenRouter from Python
  - [ ] ⭐ Anthropic API quickstart, then the prompt engineering block, part 1: [DAIR.AI guide](https://www.promptingguide.ai): zero-shot, few-shot, structured outputs
  - [ ] 🔷 First learn tokens, context windows, temperature and cost per token
- [ ] **Wed Dec 23:** Lab 02: job-post parser with structured output
  - [ ] ⭐ Add few-shot examples; compare results with and without them
- [ ] **Thu Dec 24:** light day: Namaste AI Season 5, first episodes
  - [ ] ⭐ Prompt engineering block, part 2: DAIR.AI chain-of-thought and ReAct sections
- [ ] **Fri Dec 25:** off
- [ ] **Sat Dec 26:** FastAPI session 1: routes, params, Pydantic models, docs. Start Lab 03
- [ ] **Sun Dec 27:** weekly review. 5 applications

## Week 2 · Become an AI engineer, part 1 (Dec 28 – Jan 3)

- [ ] **Mon Dec 28:** FDE W1 D1: first tool-calling agent loop. Rewrite it from memory
- [ ] **Tue Dec 29:** FDE W1 D2: frameworks and the LangChain claims agent
- [ ] **Wed Dec 30:** rebuild the claims agent in your own repo without looking
- [ ] **Thu Dec 31:** FastAPI session 2: async endpoints and httpx
  - [ ] ⭐ [anthropics/courses](https://github.com/anthropics/courses): the tool use course
- [ ] **Fri Jan 1:** off
- [ ] **Sat Jan 2:** FDE W1 D3: Claude Code, AGENTS.md, MCP and Playwright. Read Anthropic's "Building effective agents"
  - [ ] ⭐ Read `src/smolagents/agents.py` in [huggingface/smolagents](https://github.com/huggingface/smolagents) end to end (about 1,000 lines)
- [ ] **Sun Jan 3:** FastAPI session 3: dependencies and JWT auth. Weekly review. 5 applications

## Week 3 · Models, harnesses and evals (Jan 4–10)

- [ ] **Mon Jan 4:** FDE W1 D4: open and local models, routing, cost and speed comparison
- [ ] **Tue Jan 5:** FDE W1 D5: harness engineering, Claude Agent SDK, Deep Agents
- [ ] **Wed Jan 6:** Week 1 assignment, part 1
- [ ] **Thu Jan 7:** Week 1 assignment, part 2. Push it with a README
- [ ] **Fri Jan 8:** FDE W2 D1: evals and Langfuse tracing. Read Hamel Husain's evals FAQ
  - [ ] ⭐ Anthropic's evaluation guide; [DeepEval](https://github.com/confident-ai/deepeval) and [RAGAS](https://github.com/explodinggradients/ragas) quickstarts
- [ ] **Sat Jan 9:** Lab 04: evals for your job-post parser
  - [ ] ⭐ Write the checks in DeepEval
- [ ] **Sun Jan 10:** FastAPI session 4: Postgres with SQLModel and Alembic. Weekly review. 5 applications
  - [ ] ⭐ **Start interviewing from this week**; let interviews show what to learn next

## Week 4 · RAG and stateful agents (Jan 11–17)

- [ ] **Mon Jan 11:** FDE W2 D2: agentic RAG, retrieval evals, Qdrant memory over MCP
  - [ ] 🔷 30-minute embeddings warm-up first: semantic search with SentenceTransformers + FAISS, cosine similarity by hand, how ANN indexes (HNSW) work
  - [ ] 🔷 Watch the BuildLifeandAI **Week 03** video and code along (out now)
- [ ] **Tue Jan 12:** Namaste AI Season 4, episodes 9–13 (hybrid search). Lab 05, kept minimal: get hybrid search working, no UI polish
  - [ ] ⭐ [RAG_Techniques](https://github.com/NirDiamant/RAG_Techniques) `all_rag_techniques/` in order: `simple_rag` → `fusion_retrieval` → `semantic_chunking` → `reliable_rag`
  - [ ] ⭐ 🎯 Answer one question that needs **two documents**, grounded; run RAGAS on 10 queries and **diagnose the worst one** (retrieval, generation or chunking)
  - [ ] 🔷 Add cross-encoder reranking and metadata filters
  - [ ] 🔷 Watch the BuildLifeandAI **Week 04** video (out now), and Week 05 once released
- [ ] **Wed Jan 13:** FDE W2 D3: LangGraph checkpoints and human-in-the-loop. Lab 07
  - [ ] ⭐ [LangChain Academy](https://academy.langchain.com) LangGraph course; 🎯 2 tools + a planning step + recovery from a failed tool call
- [ ] **Thu Jan 14:** buffer day: catch up or rest. Optional: Scaler module 6
- [ ] **Fri Jan 15:** FDE W2 D4: agent teams, fan-out and retries
- [ ] **Sat Jan 16:** FDE W2 D5: LLM as a judge. Add a judge to Lab 04 and check it against your own labels
- [ ] **Sun Jan 17:** FastAPI session 5: SSE streaming, background tasks, errors, rate limits. Weekly review. 5 applications

## Week 5 · Become an AI engineer, part 3 (Jan 18–24)

- [ ] **Mon Jan 18:** FDE W3 D1: agent lifecycle, use-case priority, governance, client role play. FDE option: Lab 09 write-up 1
- [ ] **Tue Jan 19:** FDE W3 D2: security, prompt injection, guardrails. Lab 08
  - [ ] ⭐ Read the full [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/), then attack Lab 05 with [deepteam](https://github.com/confident-ai/deepteam) ([PyRIT](https://github.com/Azure/PyRIT) as an alternative)
  - [ ] 🔷 Least-privilege permissions for each agent tool; confirm before destructive actions
- [ ] **Wed Jan 20:** FDE W3 D3
- [ ] **Thu Jan 21:** FDE W3 D4
- [ ] **Fri Jan 22:** FDE W3 D5. Start the course capstone
- [ ] **Sat Jan 23:** finish the capstone and push it
- [ ] **Sun Jan 24:** FastAPI session 6: TestClient tests, Dockerfile, hello-world SSE deploy (check CORS, proxy timeouts, cold starts). Revisit the FDE option. Write the Project 1 client brief. 5 applications

## Week 6 · Project 1: AEO audit agent, build (Jan 25–31)

- [ ] **Mon Jan 25:** architecture sketch, repo scaffold (Next.js + FastAPI), CI with lint and tests
- [ ] **Tue Jan 26:** MCP tools: robots.txt, sitemap, page HTML, schema markup (this is Lab 06; test it from Claude Code or Cursor)
- [ ] **Wed Jan 27:** LangGraph agent that plans the audit and calls the tools
- [ ] **Thu Jan 28:** scored report with structured output
- [ ] **Fri Jan 29:** human approval step before the fix list is final
- [ ] **Sat Jan 30:** build and run the 20-site eval set. Record precision and recall
- [ ] **Sun Jan 31:** weekly review. 5 applications

## Week 7 · Project 1: production and ship (Feb 1–7)

- [ ] **Mon Feb 1:** Langfuse tracing on every run; log cost and latency per audit
  - [ ] 🔷 Version prompts in Langfuse so each trace links to a prompt version
- [ ] **Tue Feb 2:** evals in CI, so a prompt change can't silently lower the score
- [ ] **Wed Feb 3:** red-team day: prompt injection through a crawled page; fix what breaks
  - [ ] ⭐ Rerun the deepteam attacks against the agent
- [ ] **Thu Feb 4:** deploy: front end on Vercel, agent on one backend host. Checkpoint DB survives a restart; env vars in the host dashboard, not Git
- [ ] **Fri Feb 5:** README with architecture, trade-offs and eval results. FDE option: Lab 09 write-up 2
- [ ] **Sat Feb 6:** record the 3–5 minute client demo video
- [ ] **Sun Feb 7:** publish the LinkedIn post. 5 applications

## Week 8 · Project 2: shop assistant (Feb 8–14)

- [ ] **Mon Feb 8:** client brief and a sample catalog of 100–300 products
  - [ ] ⭐ First browse the take-homes in [ai-engineering-field-guide](https://github.com/alexeygrigorev/ai-engineering-field-guide) and shape Project 2 like a real one
- [ ] **Tue Feb 9:** hybrid search in Qdrant with RRF (reuse Lab 05)
- [ ] **Wed Feb 10:** agent tools: search, compare, check stock; refuse to guess prices
- [ ] **Thu Feb 11:** 50-question eval set; accuracy and hallucination rate. Then prompt caching; record cost and p95 latency before and after
- [ ] **Fri Feb 12:** deploy with tracing
- [ ] **Sat Feb 13:** README and demo video
- [ ] **Sun Feb 14:** weekly review. 5 applications

## Week 9 · Get hired (Feb 15–21)

- [ ] **Mon Feb 15:** rewrite the resume
- [ ] **Tue Feb 16:** update LinkedIn; pin both projects and `ai-labs` on GitHub
- [ ] **Wed Feb 17:** timed Python coding: 2 sets of 6 problems. FDE option: decomposition practice and Lab 09 write-up 3
- [ ] **Thu Feb 18:** AI system design practice: a support agent, a RAG system, an eval pipeline. Then 10 FastAPI questions out loud
- [ ] **Fri Feb 19:** mock deep-dive on both projects with Claude as interviewer
- [ ] **Sat Feb 20:** 15 targeted applications, each with a short note linking a project
- [ ] **Sun Feb 21:** review the 9 weeks and plan what's next

## Labs

| Lab | Skill | What you build | 🎯 Done when | Week | Status |
|---|---|---|---|---|---|
| 01 | Python basics | CLI that cleans a messy CSV of job posts into JSON | 5 pytest tests pass | 0 | In progress: cleaner works, tests next |
| 02 | LLM calls and structured output | Job-post parser returning a Pydantic model, retries on bad JSON; ⭐ few-shot vs no examples compared | Works on 10 real posts | 1 | Not started |
| 03 | FastAPI service | Job-tracker API grown over 6 FastAPI sessions: Pydantic, async, auth, Postgres, streaming LLM endpoint, tests, Docker | Tests pass in CI and it runs in Docker | 1–5 | Not started |
| 04 | Evals | 30 hand-labelled posts; pass/fail checks for Lab 02; 2 models on accuracy and cost; ⭐ checks in DeepEval | Results table in the README | 3 | Not started |
| 05 | RAG | "Ask the docs" over the MCP spec with hybrid search and cited answers; ⭐ RAG_Techniques order; 🔷 cross-encoder reranking and metadata filters | Retrieval hit rate on 20 questions; ⭐ 2-document question grounded; RAGAS on 10 queries, worst one diagnosed | 4 | Not started |
| 06 | MCP server | Built inside Project 1 on Jan 26: robots.txt and sitemap checks, used from Claude Code or Cursor | Claude can call all the tools | 6 | Not started |
| 07 | LangGraph human-in-the-loop | Refund-approval workflow that pauses for a human, survives a restart and resumes | Kill-and-resume works; ⭐ recovers from a failed tool call | 4 | Not started |
| 08 | Security | 15 prompt-injection attacks against Lab 05, plus fixes; ⭐ attacks from deepteam, mapped to OWASP Top 10; 🔷 least-privilege tool permissions | Before-and-after pass rate in the README | 5 | Not started |
| 09 | FDE option: decomposition | One-page write-ups of a vague client problem: parts, first slice, risks | 3 write-ups | 5–9 | Not started |

## ⏭️ Deferred until after I'm hired (from the guide)

- Track 1 deep dive: [LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch) ch. 3–5, [llm-course](https://github.com/mlabonne/llm-course) LLM Engineer track. 🎯 Explain why Q, K and V exist
- Track 4 inference: vLLM, mini-sglang, LeetCUDA, llm-compressor. 🎯 7B model, batch size 1 vs 32
- MLOps Zoomcamp, Chip Huyen's *AI Engineering*, Stanford CS336, multimodal
