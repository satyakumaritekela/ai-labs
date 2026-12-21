# How to Break Into AI Engineering (2026): my working copy

Source: *How To Break Into AI Engineering 2026*, The AI Engineer (theaiengineer.substack.com), last updated March 2026. My notes, mapped to my plan. Every repo link below has been checked and exists.

**How I use it:** `PROGRESS.md` stays the spine and sets the order. This file is the resource shelf I pull from when a day or lab reaches that topic. I don't read the guide front to back.

**Legend:** ⭐ = added to my plan from this guide · 🎯 = checkpoint I must pass before moving on · ⏭️ = skip for now

---

## 1. The career case, in short

- The market split rather than shrank: general SWE postings are down from their 2022 peak, while AI engineer roles have grown fast since mid-2024. All the pay figures are **US** numbers (median about $245K, Levels.fyi). Canadian pay is lower, but the skills are identical.
- Treat the numbers as marketing for the newsletter. The skills list is what matters.

## 2. What an AI engineer is

swyx's three types:
1. A SWE who uses AI tools (Cursor, Claude Code). Expected of everyone now, not a differentiator.
2. **A SWE who builds AI products**: LLMs in production, RAG, agents, prompt chains. **This is the target role.**
3. Autonomous coding agents (Devin). Research, not a job.

An AI engineer **doesn't train models**: they build production systems around existing models (Claude, GPT, Gemini, Llama). That's different from an ML engineer (training and serving pipelines) and a data scientist (insights from data).

## 3. Skill map for my path (SWE → AI engineer)

- **Already have:** APIs, system design, deployment, testing, CI/CD, Docker
- **Gap:** LLM APIs and prompt engineering, RAG patterns, agent architectures, evaluation
- **My extra gap, which the guide doesn't cover:** Python from zero, DSA for coding rounds, system design for AI systems

**Principle: don't start with theory.** Call an LLM API on day one, build basic RAG in week two, add agents in month two. Learn theory (attention and so on) when a real bug makes you need it.

---

## 4. The five tracks

### Track 1 · LLM fundamentals: *deferred until after I'm hired, except for skimming*

Why it matters: it explains why long prompts degrade, why switching models changes accuracy, and why fine-tuned models forget.

| # | Resource | What to take from it |
|---|---|---|
| 1 | [rasbt/LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch) | Ch. 3–5 (`ch03`–`ch05`): attention, GPT architecture, the pretraining loop. Skim ch. 2 (tokenization). Ch. 6–7 (fine-tuning) are optional. |
| 2 | [mlabonne/llm-course](https://github.com/mlabonne/llm-course) | Go straight to the **LLM Engineer** track (RAG, deployment, prompting). Skip the LLM Scientist track. Run the quantization notebook. |
| 3 | [HandsOnLLM/Hands-On-Large-Language-Models](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models) | Use as a visual lookup: find the diagram for whatever concept you're stuck on, then close it. |
| 4 | [rasbt/reasoning-from-scratch](https://github.com/rasbt/reasoning-from-scratch) | Optional. Skim ch. 1 for inference-time scaling. |

⏭️ Skip: [microsoft/ML-For-Beginners](https://github.com/microsoft/ML-For-Beginners) (classical ML), [microsoft/AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) (no code), [karpathy/nn-zero-to-hero](https://github.com/karpathy/nn-zero-to-hero) (no updates since 2023), [karpathy/LLM101n](https://github.com/karpathy/LLM101n) (archived).

🎯 **Checkpoint:** in Raschka's attention code, explain why Q, K and V each exist and what breaks if you remove one.

### Track 2 · RAG and retrieval: ⭐ core, Lab 05

Why it matters: RAG is how most companies ship AI. It appears in almost every job listing. If you learn one pattern, learn this one.

| # | Resource | What to take from it |
|---|---|---|
| 1 | ⭐ [dair-ai/Prompt-Engineering-Guide](https://github.com/dair-ai/Prompt-Engineering-Guide) ([promptingguide.ai](https://www.promptingguide.ai)) | Prerequisite. The **chain-of-thought** and **ReAct** sections. Bookmark it rather than reading it all. |
| 2 | ⭐ [NirDiamant/RAG_Techniques](https://github.com/NirDiamant/RAG_Techniques) | In this order: `all_rag_techniques/simple_rag.ipynb` → `fusion_retrieval.ipynb` (hybrid dense + sparse search, which production uses) → `semantic_chunking.ipynb` → `reliable_rag.ipynb`. Plain `.py` versions are in `all_rag_techniques_runnable_scripts/`. Don't run all 20+. |
| 3 | [openai/openai-cookbook](https://github.com/openai/openai-cookbook) | Search for "RAG" and "embeddings". Save function calling for Track 3. |
| 4 | [anthropics/courses](https://github.com/anthropics/courses) | The **tool use** course, which bridges retrieval and agents. |

Extra references (from the roadmap): [pguso/rag-from-scratch](https://github.com/pguso/rag-from-scratch) (no frameworks, every function explained), [patchy631/ai-engineering-hub](https://github.com/patchy631/ai-engineering-hub) (step-by-step RAG projects). Vector databases: pgvector first (Postgres), then Qdrant or Pinecone.

⏭️ Skip: hands-on-llms (archived), [gkamradt/langchain-tutorials](https://github.com/gkamradt/langchain-tutorials) (2024, old LangChain API), pre-2025 LlamaIndex tutorials (import paths changed), any "RAG in 10 minutes" tutorial that uses a default text splitter.

🎯 **Checkpoint:** take 10 documents I actually care about. Build naive RAG in **under 50 lines** (embed, store, retrieve, generate). Ask a question that needs information from **two different documents**. The answer must be accurate and grounded, or I go back to RAG_Techniques.

### Track 3 · AI agents: ⭐ core, Labs 06–07 plus FDE course weeks

Why it matters: it's the fastest-growing kind of AI job listing and the one with the fewest qualified people. **MCP** is becoming the standard way agents connect to tools: "USB for AI tools".

| # | Resource | What to take from it |
|---|---|---|
| 1 | [panaversity/learn-agentic-ai](https://github.com/panaversity/learn-agentic-ai) | The OpenAI Agents SDK and MCP sections. Skip Dapr/Kubernetes. |
| 2 | [huggingface/agents-course](https://github.com/huggingface/agents-course) | Smolagents, LlamaIndex and LangGraph units. Skip unit 1. Do the **agentic RAG** unit. |
| 3 | ⭐ [LangChain Academy](https://academy.langchain.com): LangGraph course | Persistent state and multi-step agents, which feeds Lab 07. |
| 4 | ⭐ [huggingface/smolagents](https://github.com/huggingface/smolagents) | Read `src/smolagents/agents.py` end to end (about 1,000 lines). It's the whole framework and teaches how tool calls get resolved. One afternoon. |

Extra: [NirDiamant/GenAI_Agents](https://github.com/NirDiamant/GenAI_Agents) (45 notebooks, for extra practice only).

Rules: build against the raw model APIs before any framework. Skip any tutorial that invents a custom tool protocol, because MCP replaces that.

⏭️ Skip: [AutoGPT](https://github.com/Significant-Gravitas/AutoGPT), [BabyAGI](https://github.com/yoheinakajima/babyagi), [MetaGPT](https://github.com/FoundationAgents/MetaGPT), [microsoft/ai-agents-for-beginners](https://github.com/microsoft/ai-agents-for-beginners) (Azure-specific).

🎯 **Checkpoint:** an agent with **two tools** (an API call and a database read), a **planning step** before it acts, and **recovery from a failed tool call** (retry or route around it, no crash).

### Track 4 · Hardware and inference: ⏭️ deferred (I'll use hosted APIs)

Come back to this after I'm hired, or when cost or latency hits a ceiling.

| # | Resource | What to take from it |
|---|---|---|
| 1 | [vllm-project/vllm](https://github.com/vllm-project/vllm) | Deploy a model, measure throughput, read the PagedAttention post. Understand continuous batching. |
| 2 | [sgl-project/mini-sglang](https://github.com/sgl-project/mini-sglang) | Trace one request from prompt to tokens. |
| 3 | [xlite-dev/LeetCUDA](https://github.com/xlite-dev/LeetCUDA) | Tensor Cores and Flash Attention sections. |
| 4 | [xlite-dev/Awesome-LLM-Inference](https://github.com/xlite-dev/Awesome-LLM-Inference) | Reference for specific techniques (speculative decoding, KV cache). |
| 5 | [vllm-project/llm-compressor](https://github.com/vllm-project/llm-compressor) | One W4A16 or FP8 quantization run: the size vs speed vs quality trade-off. |

⏭️ Skip: general cloud courses, pre-2025 inference tutorials, CUDA tutorials that stop at matrix multiplication.

🎯 **Checkpoint (later):** a 7B model on vLLM; tokens/sec at batch size 1 vs 32, and why they differ.

### Track 5 · Security and evaluation: ⭐ core, Labs 04 and 08

Why it matters: nobody gets production access without proving the system works and showing it has been red-teamed.

| # | Resource | What to take from it |
|---|---|---|
| 1 | ⭐ [confident-ai/deepeval](https://github.com/confident-ai/deepeval) | Works like pytest for LLMs, with 50+ metrics for RAG, agents and chat. Start every eval pipeline here. **Lab 04.** |
| 2 | ⭐ [explodinggradients/ragas](https://github.com/explodinggradients/ragas) | RAG metrics: faithfulness, answer relevancy, context precision. **Labs 04–05.** |
| 3 | ⭐ [Azure/PyRIT](https://github.com/Azure/PyRIT) | Microsoft's red-teaming framework. **Lab 08.** |
| 4 | ⭐ [confident-ai/deepteam](https://github.com/confident-ai/deepteam) | 50+ vulnerabilities and 20+ attack methods, mapped to OWASP, NIST and MITRE. **Lab 08.** |

Essential reading:
- ⭐ [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/): read the full document. It's the threat model for **Lab 08**.
- ⭐ Anthropic's evaluation guide: designing test cases, scoring rubrics, regression testing.
- Braintrust: an eval platform for later, once evals outgrow scripts.

⏭️ Skip: Great Expectations (data validation), MLflow evaluation (classical ML metrics), Giskard (for now), single-metric eval tools.

🎯 **Checkpoint:** run RAGAS faithfulness and answer relevancy on 10 queries against my RAG. Take the lowest-scoring query and **diagnose why**: was it a retrieval, generation or chunking failure?

---

## 5. Also considered and cut: bookmarks only

- References: [labmlai/annotated_deep_learning_paper_implementations](https://github.com/labmlai/annotated_deep_learning_paper_implementations), [Hannibal046/Awesome-LLM](https://github.com/Hannibal046/Awesome-LLM), [EthicalML/awesome-production-machine-learning](https://github.com/EthicalML/awesome-production-machine-learning), [louisfb01/start-machine-learning](https://github.com/louisfb01/start-machine-learning)
- Covered better by something else: [d2l-ai/d2l-en](https://github.com/d2l-ai/d2l-en), [NirDiamant/GenAI_Agents](https://github.com/NirDiamant/GenAI_Agents), [Infatoshi/cuda-course](https://github.com/Infatoshi/cuda-course), [philschmid/deep-learning-pytorch-huggingface](https://github.com/philschmid/deep-learning-pytorch-huggingface), [SkafteNicki/dtu_mlops](https://github.com/SkafteNicki/dtu_mlops)
- Too niche: [huggingface/smol-course](https://github.com/huggingface/smol-course), [decodingml/llm-twin-course](https://github.com/decodingml/llm-twin-course), [goabiaryan/awesome-gpu-engineering](https://github.com/goabiaryan/awesome-gpu-engineering)

## 6. After the tracks, once hired

- Production: [DataTalksClub/mlops-zoomcamp](https://github.com/DataTalksClub/mlops-zoomcamp), Chip Huyen's [AI Engineering book](https://github.com/chiphuyen/aie-book)
- Going deeper: Google DeepMind AI Research Foundations, Stanford CS336 (language modelling from scratch)
- Quick ramps: DeepLearning.AI short courses (the **Agent Memory** and **MCP** ones stand out), [microsoft/generative-ai-for-beginners](https://github.com/microsoft/generative-ai-for-beginners) as a lookup
- Next layer: multimodal (vision APIs, Whisper and real-time voice)

---

## 7. SWE → AI engineer roadmap, mapped onto my plan

The guide assumes 6 months. I'm compressing it to about 9 weeks, so Track 4 waits and so does the deeper part of Track 1.

### ⚠️ Three mistakes SWEs make in month one
1. **Over-engineering before the model works.** Get the prompt, retrieval and model working in a script first, then build infrastructure around it.
2. **Treating LLM output like a database query.** The same input gives different output. Design tests, error handling and UI copy for that variation.
3. **Treating the LLM like a swappable microservice.** Changing models breaks prompts, eval scores and edge cases. Prompts, chunking and thresholds are tied to the model you chose.

### Phase A · "Make an LLM do something useful" (guide months 1–2 → my Weeks 1–4)
- [ ] First API call: Anthropic or OpenAI quickstart (**Dec 22**)
- [ ] ⭐ **A full block on prompt engineering** with the DAIR.AI guide: few-shot, chain-of-thought, structured outputs (**Dec 22–24**, see `PROGRESS.md`)
- [ ] RAG **without frameworks**: chunk, embed, store, retrieve, generate (RAG_Techniques, OpenAI cookbook, pgvector or Qdrant) (**Lab 05, Jan 12**)
- [ ] Optional: Raschka ch. 3–5 and mlabonne's LLM Engineer track
- 🎯 **Guide checkpoint:** a bot that answers questions about real docs with embeddings and Claude. Answers must be grounded, not hallucinated. Mine is Lab 05 ("ask the docs" over the MCP spec).

### Phase B · "Make it production-grade" (guide months 3–4 → my Weeks 2–5)
- [ ] Agent primitives: Anthropic tool use docs or OpenAI function calling (**FDE W1, Dec 28**)
- [ ] anthropics/courses tool-use course; panaversity; HF agents course; LangChain Academy (LangGraph)
- [ ] Build agent loops directly against the API before using frameworks
- [ ] ⭐ Evals: RAGAS on the RAG lab first, then DeepEval as agents get added (**Labs 04–05**)
- 🎯 **Guide checkpoint:** a **support ticket router** with eval scores. My Project 1 (AEO audit agent: MCP tools, LangGraph, structured report, 20-site eval set) meets the same bar, so no extra project.
- Extra references: [jamwithai/production-agentic-rag-course](https://github.com/jamwithai/production-agentic-rag-course) (hybrid retrieval, agentic RAG, Langfuse)
- ⭐ **Start interviewing in this phase. Don't wait for the end.**

### Phase C · "Ship it" (guide months 5–6 → my Weeks 6–9)
- [ ] Deploy an AI feature that real people use, with a URL (Projects 1 and 2, Weeks 6–8)
- [ ] Hosted API path: ⭐ Langfuse or Helicone for observability, ⭐ **prompt caching** to cut cost, latency profiling of the pipeline
- [ ] Reference projects: [anthropics/anthropic-quickstarts](https://github.com/anthropics/anthropic-quickstarts)
- [ ] ⭐ Security before shipping: PyRIT and deepteam (**Lab 08**)
- [ ] ⭐ Browse the take-homes in [alexeygrigorev/ai-engineering-field-guide](https://github.com/alexeygrigorev/ai-engineering-field-guide) and shape Project 2 like a real one (**Feb 8**)
- 🎯 **Guide checkpoint:** a deployed system real people use. A URL, not a certificate.

---

## 8. What the guide does NOT cover (my plan does)

- Python fundamentals: Week 0–1
- DSA and Python coding rounds: daily practice
- System design for AI ("design a RAG system", "design a support agent")
- Building an MCP **server** (Lab 06), not only using MCP
- FDE-style problem decomposition write-ups (Lab 09)
- Job search: resume, Canadian market, networking, behavioural rounds
