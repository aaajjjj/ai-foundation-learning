# Syllabus gaps for an AI engineer / forward deployed engineer (FDE), as of December 2026

Scope: compare the 13 curriculum groups in AGENTS.md with 2025-2026 job postings and respected
curricula. These are recommendations only. Removals are flagged for the learner to decide, not made.

## What do 2025-2026 AI engineer and FDE job postings list as required skills?

### Takeaway
Postings from OpenAI, Anthropic, Scale and Palantir agree on three things: production full-stack coding (mostly Python, plus JS/TS), building and evaluating LLM systems (evals come up again and again), and customer-facing delivery (discovery, scoping, trade-offs, stakeholder communication). The syllabus already covers LLM technique well. It underweights **evals as a delivery discipline**, **customer and delivery skills**, **backend and production engineering**, and **packaging deliverables** such as MCP servers, sub-agents and skills.

### Cited Findings
- OpenAI FDE (SF) responsibilities: "Own technical delivery across multiple deployments from first prototype to stable production"; "Build full-stack systems"; "Embed closely with customer teams, understand their needs, and guide adoption"; "Scope work, sequence delivery, and remove blockers early"; "Make trade-offs between scope, speed, and quality"; "Codify working patterns into tools, playbooks, or building blocks"; "Share field feedback that helps Research and Product understand where the models succeed and where they can improve." Success is measured by "eval-driven feedback that changes product and model roadmaps." — [OpenAI careers: FDE SF](https://openai.com/careers/forward-deployed-engineer-(fde)-sf-san-francisco/)
- OpenAI FDE qualifications: 5+ years in engineering or technical deployment, including customer-facing work; "production-grade code across frontend and backend using Python, JavaScript, or comparable stacks"; "built or deployed systems powered by LLMs"; "understand how model behaviour affects product experience"; "Communicate clearly with engineers, product teams, and customer stakeholders." — [OpenAI careers: FDE SF](https://openai.com/careers/forward-deployed-engineer-(fde)-sf-san-francisco/)
- OpenAI also runs an "FDE, AI Infra" variant focused on inference infrastructure and semiconductors, plus Forward Deployed Software Engineer roles ($185K–$325K in SF according to the search snippet). — [OpenAI careers: FDE AI Infra](https://openai.com/careers/forward-deployed-engineer-(fde)-ai-infra-sf-san-francisco/), [OpenAI careers: FDSE SF](https://openai.com/careers/forward-deployed-software-engineer-sf/)
- Anthropic FDE, Applied AI responsibilities: "Work within customer systems to build production applications with Claude models"; "Deliver technical artifacts for customers like MCP servers, sub-agents, and agent skills"; "white glove deployment support … in enterprise environments." Qualifications: "Production experience with LLMs including advanced prompt engineering, agent development, evaluation frameworks"; "proficiency in Python"; "Strong communication skills to conduct discovery with customers"; "convey technical concepts to diverse stakeholders." The listing was removed on June 18, 2026. — [Built In mirror of Anthropic posting](https://builtin.com/job/forward-deployed-engineer/7698230)
- Anthropic FDE postings ask for "4+ years of experience in a technical, customer facing role or as a Software Engineer with consulting experience" (search snippet, not verified on the full page). — [Anthropic Greenhouse](https://job-boards.greenhouse.io/anthropic/jobs/4985877008)
- Scale AI Applied AI/evals postings: "Design rigorous evaluation frameworks using offline benchmarks, online A/B experiments, golden datasets, regression suites, LLM-as-a-Judge, and human evaluation"; building LLM-as-a-Judge autoraters; writing human annotator guidelines and rubrics; "evaluation, monitoring, and observability for LLM-powered systems in production" (search snippets of several postings). — [Scale Evals Engineer](https://jobs.accel.com/companies/scale-ai/jobs/72061344-evals-engineer-applied-ai), [Scale Frontier Agents Engineer](https://jobs.accel.com/companies/scale-ai/jobs/88423424-senior-frontier-agents-engineer-applied-ai)
- Palantir FDSE: "work directly with customers to quickly understand their greatest problems and design and implement solutions to use data against them"; prefers a CS, math or physics background. — [Palantir Lever posting](https://jobs.lever.co/palantir/7ea66860-ae93-4139-9388-b7284cb33f37)
- Pragmatic Engineer (Aug 12, 2025, with a 2026 update): OpenAI FDE projects run in three phases (scoping, validation with evals, delivery). Required skills include solid software engineering fundamentals, LLMs, vector DBs, prompt engineering, agent architecture and orchestration, debugging, deployment, data integration, building evals, and generalizable abstractions instead of one-off code. Customer skills include scoping, asking clarifying questions, empathy, and judgment about saying no. Palantir: "FDEs responsibilities look similar to those of a startup CTO." Ramp principle: "Always be scoping." The 2026 update says FDE ads increasingly read like "AI-native" solutions architect and product engineer hybrids. — [The Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers)
- Pragmatic Engineer: FDEs differ from solutions engineers because they write production code on customer systems and contribute back to the core product. — [The Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers)
- swyx's "Rise of the AI Engineer": AI engineers own product-specific data and evals, work in Python and JavaScript, use both proprietary and small open models, and follow "fire, ready, aim" (prototype with prompts first, then collect data and fine-tune). — [Latent Space](https://www.latent.space/p/ai-engineer)

### Inferences
Proposed additions, each mapped to a group:
1. **Customer discovery, scoping and delivery** (FDE-critical). This needs a **new group**, for example "14. Delivering AI for a customer." It would cover discovery interviews, turning a vague request into a scoped use case with success metrics, prototype-to-production phases, scope/speed/quality trade-offs, demos, writing a short design doc, explaining model limits to non-technical stakeholders, and reporting field feedback. Why: every FDE posting above lists it, and the syllabus has no lesson on it. Sources: OpenAI FDE posting, Anthropic posting, Pragmatic Engineer.
2. **Evals as the success metric for a delivery.** Group 12 covers the tools, but it should come earlier and go deeper: golden datasets, rubrics, LLM-as-judge calibration against human labels, offline versus online (A/B) evaluation, and regression suites gating releases. Why: OpenAI measures FDE success by evals, and Scale lists every one of these methods. Recommend **moving group 12 earlier** (see ordering). Sources: OpenAI, Scale.
3. **Backend and full-stack production basics.** This could be a new short group or a prerequisite inside group 5. It would cover a small Python web service (FastAPI is one common choice), async calls, streaming responses to a frontend, background jobs and queues, timeouts, and a minimal JS/TS frontend. Why: OpenAI requires "production-grade code across frontend and backend," and swyx names Python plus JS. FastAPI, queues and async are my own concrete picks; postings say "full-stack" without naming tools.
4. **Packaging deliverables: MCP servers, sub-agents and agent skills.** Group 9 (and 8 for skills) covers MCP conceptually. Add a lesson on shipping an MCP server, a sub-agent or a skill as a customer artifact. Why: the Anthropic posting names these deliverables explicitly.
5. **Generalizing from one-off work to reusable building blocks.** This belongs in group 8 or the new group 14. Why: OpenAI wants people who "codify working patterns into tools, playbooks," and Pragmatic Engineer says the same.
6. **Data integration with customer systems.** This could be added to group 7 or form a new data group. It would cover ingesting from enterprise sources (databases, SaaS APIs, file shares), document parsing (PDFs, tables, OCR), access control on retrieved data, and incremental re-indexing. Why: Pragmatic Engineer lists data integration, Palantir's role is about "use data against" customer problems, and Chip Huyen has a full Dataset Engineering chapter. The specific PDF/OCR emphasis is my own inference, not something a posting stated.

### Gaps
- I could not retrieve full Anthropic Greenhouse posting text (the fetch returned an index page), so I relied on a Built In mirror of a now-removed listing.
- I found no Databricks AI engineer posting. Palantir's blog posts on FDEs did not surface, so its job postings and Pragmatic Engineer stand in.
- No posting I read named vLLM, quantization, FastAPI, queues, PII handling or secrets management explicitly. Those items rest on curricula (below) or general engineering practice, not on postings.
- Pay figures come from search snippets and job-board mirrors. They are indicative only.

## What do respected curricula include that this syllabus lacks?

### Takeaway
The syllabus already maps closely onto roadmap.sh's AI Engineer roadmap. The biggest missing curriculum topics come from Chip Huyen's *AI Engineering*: **inference optimization**, **dataset engineering**, **AI engineering architecture and user feedback**, and **planning AI applications** (use-case evaluation). FSDL adds **UX for language interfaces** and **LLMOps**. Hugging Face now teaches **context engineering for code agents** and **post-training**.

### Cited Findings
- Chip Huyen, *AI Engineering* (O'Reilly), table of contents: 1 Intro (including "Planning AI Applications" and "The AI Engineering Stack"); 2 Understanding Foundation Models (training data, modeling, post-training, sampling); 3 Evaluation Methodology (language-modeling metrics, exact evaluation, AI as a judge, comparative evaluation); 4 Evaluate AI Systems (criteria, model selection, evaluation pipeline); 5 Prompt Engineering (including "Defensive Prompt Engineering"); 6 RAG and Agents (including Memory); 7 Finetuning (including "Memory Bottlenecks"); 8 Dataset Engineering (curation, augmentation and synthesis, processing); 9 Inference Optimization; 10 AI Engineering Architecture and User Feedback. — [aie-book ToC on GitHub](https://github.com/chiphuyen/aie-book/blob/main/ToC.md)
- Two of the book's ten chapters are about evaluation, and evaluation comes before prompting, RAG and agents. — [aie-book ToC](https://github.com/chiphuyen/aie-book/blob/main/ToC.md)
- roadmap.sh AI Engineer roadmap (PDF outline): intro and AI vs ML engineer; LLMs, inference, training, embeddings, vector DBs; RAG; prompt engineering; agents; managing tokens (max tokens, token counting, pricing); AI safety and ethics (prompt injection, bias, security and privacy); multimodal; AI code editors. — [roadmap.sh PDF](https://roadmap.sh/pdfs/roadmaps/ai-engineer.pdf), [roadmap.sh/ai-engineer](https://roadmap.sh/ai-engineer)
- FSDL LLM Bootcamp (Spring 2023): Launch an LLM App in One Hour; LLM Foundations; Prompt Engineering; Augmented Language Models; Project Walkthrough; **UX for Language User Interfaces**; **LLMOps**; How to Train Your Own LLM; Agents. The page notes the material is dated. — [FSDL LLM Bootcamp](https://fullstackdeeplearning.com/llm-bootcamp/)
- Hugging Face Learn currently offers: LLM Course, **Context Course** ("context engineering for code agents"), **a smol course** (post-training), Agents Course, Audio, Computer Vision, Diffusion, Deep RL, Open-Source AI Cookbook, and others. — [Hugging Face Learn](https://huggingface.co/learn)

### Inferences
Further proposed additions:
7. **Inference optimization and serving** (fits group 5, or a new "Serving and cost engineering" group). Topics: why latency is split into time-to-first-token and per-token time, KV cache, batching, quantization, distillation and smaller models, speculative decoding, an open-weight serving engine such as vLLM, managed inference providers, and API versus self-hosted cost break-even. Why: a full chapter of Huyen's book is on this, and OpenAI has a dedicated FDE AI Infra role. Group 3 only touches latency and cost at the sampling level.
8. **Cost engineering and model routing** (groups 3 and 5). Topics: token economics per request and per user, prompt caching (now in group 4, so cross-link it), batch APIs, routing between cheap and expensive models, and caching responses. Why: roadmap.sh has a "Managing Tokens / Pricing" node, and Huyen covers it under inference optimization and architecture. No posting I read listed it explicitly, so this is a judgment call. Customers commonly ask about cost.
9. **Reasoning models and test-time compute** (group 3 or 5). Topics: what extended thinking or reasoning effort does, how it trades latency and cost for accuracy, and when to use it. Why: group 5 mentions "reasoning models" only in a provider list, and group 4 covers chain-of-thought as a prompting concept. Inference: modern provider APIs expose reasoning budgets as a parameter. I did not fetch a primary source on this here.
10. **Dataset engineering** (group 2, 12 or 13). Topics: curating eval and fine-tuning data, synthetic data generation, deduplication and cleaning. Why: this is Huyen chapter 8, and it feeds both evals and fine-tuning.
11. **AI application architecture and user feedback loops** (a new "LLM system design" lesson set, or in group 12). Topics: a reference architecture (gateway, guardrails, router, cache, retrieval, model, observability) plus collecting explicit and implicit user feedback. Why: this is Huyen chapter 10, and it doubles as preparation for system-design interviews.
12. **Planning and use-case evaluation / AI product sense and UX** (group 1, plus a lesson near 12). Topics: whether a use case should use AI, how to set success metrics and a baseline, how to design for model failure (confirmations, citations, undo, human in the loop), and streaming UX. Why: Huyen's "Planning AI Applications," FSDL's "UX for Language User Interfaces," and OpenAI's "understand how model behaviour affects product experience."
13. **Guardrails as a system component** (group 11). Group 11 already lists input/output constraints and moderation. Make "guardrails" an explicit named pattern with a worked example: input classifiers, output validation, PII redaction, and refusal fallbacks. Why: Huyen's "Defensive Prompt Engineering" and roadmap.sh's security and privacy node. Add **secrets handling** for API keys and **PII handling in logs and traces**. These are inferred from general practice. AGENTS.md already enforces never writing secrets to files, but the curriculum does not teach it.
14. **Agent reliability and failure modes** (group 9). Topics: loops, tool-call errors, compounding errors over long horizons, cost blowups, sandboxing, and evaluating agents with trajectories versus final outcomes. Why: Scale has Agent Oversight and Frontier Agents eval roles, and Pragmatic Engineer lists agent architecture and orchestration. Group 8's harness section partly covers this, so it may only need an explicit "failure modes" lesson.

### Gaps
- roadmap.sh's interactive node list did not render. The PDF outline may be condensed, so any additional roadmap.sh nodes are unverified.
- I did not fetch the full Hugging Face LLM Course or Context Course chapter lists.
- I found no current (2025-2026) FSDL successor curriculum. The bootcamp is from 2023.

## Which syllabus items might be too niche for "fundamentals"? (flag only; ask before removing)

### Takeaway
Most groups are well supported. The candidates for trimming or moving to "optional comparison" are long vendor and framework lists and the data catalogs. No posting or curriculum I read named DataHub, Atlan, PostHog or Modus.

### Cited Findings
- Postings emphasize capability (prompting, agents, evals, MCP, Python, full-stack) rather than specific frameworks. The Anthropic posting names no framework, and the OpenAI posting says "Python, JavaScript, or comparable stacks." — [Anthropic posting mirror](https://builtin.com/job/forward-deployed-engineer/7698230), [OpenAI FDE](https://openai.com/careers/forward-deployed-engineer-(fde)-sf-san-francisco/)
- Huyen's ToC is organized by concept (evaluation, RAG, agents, inference optimization), not by vendor. — [aie-book ToC](https://github.com/chiphuyen/aie-book/blob/main/ToC.md)

### Inferences (flags, not removals)
- **Group 8: DataHub, Atlan, PostHog, Modus.** These are data catalog and product-analytics tools, not fundamentals, and no source mentioned them. Suggest making them optional reading or asking the learner.
- **Group 9: OpenAI AgentKit, Vertex AI Agent Builder.** These are vendor platform products that change quickly. Suggest keeping one SDK as the worked example and moving the rest into a single comparison table.
- **Group 12: six observability and eval tools (LangSmith, Langfuse, Helicone, Arize, DeepEval, RAGAS).** Teaching the concepts (traces, spans, eval datasets) matters more. Suggest one worked tool plus a comparison table.
- **Group 7: LangChain, LlamaIndex, Haystack, RAGFlow comparison**, and **group 10's** LangChain/LlamaIndex comparison repeat each other. Suggest one comparison, done once.
- **Group 10: "vibe coding" tool survey (six tools)** and **image/video generation** are lower priority for FDE interviews than evals or system design. Suggest making them optional.
- **Group 2: CNNs and RNNs.** These are useful history, but they could shrink to one lesson that leads into transformers. Group 2 as a whole is still worth keeping (Huyen chapter 2 covers foundation-model internals).
- **Group 6: the long list of vector stores (8) and embedding providers (5).** Suggest one store plus a comparison table, which AGENTS.md already implies with "use one provider … keep the alternatives available for comparisons."

### Gaps
- There is no empirical data on how often interviewers ask about specific tools. These flags are judgment calls.

## What order would an expert recommend, to get interview-ready fastest while building real fundamentals?

### Takeaway
Huyen's book puts evaluation right after model foundations and before prompting, RAG and agents. OpenAI's FDE process runs scope, then validate with evals, then deliver. Both suggest pulling evals and product framing forward and treating model internals (group 2) as "just enough."

### Cited Findings
- Huyen's order: intro and planning, then foundation models, then evaluation (2 chapters), then prompting, then RAG and agents, then fine-tuning, then dataset engineering, then inference optimization, then architecture and feedback. — [aie-book ToC](https://github.com/chiphuyen/aie-book/blob/main/ToC.md)
- OpenAI FDE project phases: scoping, then validation with evals, then delivery. — [The Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers)
- FSDL starts with "Launch an LLM App in One Hour" before covering foundations. — [FSDL LLM Bootcamp](https://fullstackdeeplearning.com/llm-bootcamp/)
- swyx: "fire, ready, aim." Prototype first, then gather data and fine-tune. — [Latent Space](https://www.latent.space/p/ai-engineer)

### Inferences
Suggested order (my synthesis of the sources above):
1. Group 1 (role, plus the new planning and use-case lesson), then a quick "ship a tiny LLM app" lesson (FSDL style) using groups 3 and 5 basics: an API call, tokens, cost.
2. Group 3 (tokens and generation) and group 4 (directing an LLM, structured output, function calling).
3. **Group 12, early slice:** a small labeled eval set and LLM-as-judge. Every later lesson is measured with it.
4. Group 6, then group 7 (embeddings, then RAG, including data ingestion and parsing).
5. Group 9 plus the harness half of group 8 (tool loop, MCP, agent failure modes, packaging an MCP server or skill).
6. The new serving and cost lessons (caching, routing, batching, reasoning-model trade-offs, quantization and vLLM at concept level).
7. Group 11 (guardrails, security, PII) and the rest of group 12 (observability, regression, online feedback).
8. New group 14 (customer discovery, scoping, demos, design docs) plus LLM system-design practice that ties everything together. This is the main interview prep for FDE loops.
9. Group 2 depth, group 13 (fine-tuning, dataset engineering), then group 10 (multimodal) as needed.
- Keep group 2 "just in time": teach vectors, dot products, probability and loss when groups 3 and 6 need them, rather than front-loading the whole ML curriculum.

### Gaps
- I found no published FDE interview rubric from OpenAI, Anthropic or Palantir that would confirm which topics interviewers weight most. The order above is inferred.
