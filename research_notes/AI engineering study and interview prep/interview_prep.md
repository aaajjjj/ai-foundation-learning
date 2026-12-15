# Interview prep for AI engineer, LLM/GenAI engineer and forward deployed engineer (FDE) roles (as of 2026-12-05)

Method note: GitHub star counts and last-commit dates were pulled live with the GitHub API (`gh api repos/<repo>` and `.../commits?per_page=1`) on 2026-12-05. Question counts come from the downloaded READMEs: either the repo's own claim or a count of the list items. Interview-loop details come from third-party prep sites and forum posts unless marked **official**. Treat every round structure, pass rate and question list as **anecdotal** unless an official page is cited.

## 1. Which GitHub repos collect LLM, GenAI or AI engineer interview questions, and how good are they?

### Takeaway
The two most current and broadest free repos are amitshekhariitbhu/ai-engineering-interview-questions and its company-by-company sibling pallavi-shekhar/ai-engineering-interview-questions-company-wise. Both were committed to on 2026-12-05 and cover agents, MCP, harness engineering, evals and system design. Their answers are links to the maintainer's own blog and videos, and many questions still have no answer. The older, well-known repos (llmgenai, KalyanKS, Devinterview, chiphuyen) are fine for fundamentals, but they predate MCP and agents, or they hold their answers behind a paid book, course or site.

### Cited findings: repo ratings table

| Repo | Stars | Last commit | Size | Answers? | Coverage | Rating |
|---|---|---|---|---|---|---|
| [amitshekhariitbhu/ai-engineering-interview-questions](https://github.com/amitshekhariitbhu/ai-engineering-interview-questions) | 3,869 | 2026-12-05 | about 630 questions (bullet count). 348 "Answer:" links | Partly. Answers link to Outcome School blog posts and YouTube (free) | Must-know topics (LLM, RAG, MCP, Agent, fine-tuning, quantization), LLM fundamentals, prompting, RAG, agents (including "Harness Engineering", ReAct, agent memory), fine-tuning, vector databases, AI system design, LLMOps, evaluation, safety, multimodal, infrastructure, coding, behavioral. Fundamentals, RAG, agents, MCP, system design and evals are all covered | High for breadth and freshness. Answers come from one author's blog, so verify them against primary docs |
| [pallavi-shekhar/ai-engineering-interview-questions-company-wise](https://github.com/pallavi-shekhar/ai-engineering-interview-questions-company-wise) | 2,157 | 2026-12-05 | about 610 questions. 255 answer links | Partly (same Outcome School links) | Shared question bank plus per-company sections (Anthropic, OpenAI, Google DeepMind, Meta, ...). Each company section has the publicly reported interview loop and an "Applied and Forward-Deployed Scenarios" subsection. Says "Questions are compiled from publicly reported interview experiences" | High as a map of what each company emphasizes. The loops it reports are anecdotal |
| [ombharatiya/AI-Engineer-Interview-Questions](https://github.com/ombharatiya/AI-Engineer-Interview-Questions) | 342 | 2026-11-05 | Says it has "1,254 questions with worked answers, 10 system design case studies, 19 runnable coding challenges" | Yes, by its own claim (worked answers in the repo; not independently checked) | Company-specific files for about 30 companies, including Anthropic, OpenAI, Scale AI, Databricks, Palantir and Sierra, plus role-based study maps | Promising and current. Its size claim is unverified. The maintainer sells mock interviews |
| [alirezadir/AIMLInterviews](https://github.com/alirezadir/AIMLInterviews) (formerly Machine-Learning-Interviews) | 10,683 | 2026-10-08 | A guide, not a question bank | Study guide and notes | Says it is "updated for 2026 with expanded LLM, multimodal AI, post-training, and GenAI system-design content". Covers ML and GenAI system design, ML fundamentals, coding and behavioral. Aimed at FAANG MLE and applied scientist loops | High for ML and GenAI system design and loop strategy. Weaker for AI-engineer-specific RAG, agent and MCP drills. Also advertises paid coaching |
| [chiphuyen/ml-interviews-book](https://github.com/chiphuyen/ml-interviews-book) ([site](https://huyenchip.com/ml-interviews-book/)) | 4,826 | 2025-03-21 | Book (question count not verified) | Hints only for many questions; not full answers | Classic ML: math, statistics, ML fundamentals, how the interview process works. Written before LLMs became the focus | Good for the "Model and data foundations" stage. No RAG, agents or MCP |
| [llmgenai/LLMInterviewQuestions](https://github.com/llmgenai/LLMInterviewQuestions) | 1,966 | 2025-02-12 | "100+" questions in 16 sections (about 135 list items) | **No** in the repo. Answers are a paid course at masteringllm.com ("50% off" code) | Prompting, RAG, chunking, embeddings, vector database internals, search algorithms, LLM internals, SFT, RLHF/DPO, evaluation, hallucination control, deployment, agents, prompt hacking, case studies | Good question list. Stale (no commits since early 2025, no MCP). No free answers |
| [KalyanKS-NLP/LLM-Interview-Questions-and-Answers-Hub](https://github.com/KalyanKS-NLP/LLM-Interview-Questions-and-Answers-Hub) | 1,117 | 2026-02-09 | "100+" questions (about 120 rows) | Yes, free answer files in the repo (an expanded paid book is also offered) | Mostly LLM internals: positional embeddings, KV cache, quantization, tokenization, self-attention, complexity. 0 mentions of MCP or eval in the README | Good free answers for transformer and inference fundamentals. Thin on applied engineering |
| [KalyanKS-NLP/RAG-Interview-Questions-and-Answers-Hub](https://github.com/KalyanKS-NLP/RAG-Interview-Questions-and-Answers-Hub) | 686 | 2025-12-21 | "100+ RAG interview questions with answers" | Yes (per the repo) | RAG only | Useful companion for the RAG stage |
| [Devinterview-io/llms-interview-questions](https://github.com/Devinterview-io/llms-interview-questions) | 1,086 | 2026-02-17 | "63 Must-Know LLMs Interview Questions in 2026" | Some answers inline. "All 63 answers" are on devinterview.io, where access may be gated (not verified) | General LLM concepts. 0 MCP mentions | Low to medium. Mostly a funnel to the site. Searching for a Devinterview-io RAG repo returned nothing; `Devinterview-io/rag-interview-questions` returned 404 |
| [ather-techie/rag-interview-system](https://github.com/ather-techie/rag-interview-system) | 203 | 2026-12-01 | Says "1619 questions & 52 RAG types", plus system-design scenarios | Says it includes answers | RAG in depth: system design, evals | Niche but deep for RAG. Not checked in detail |
| [themanojdesai/genai-llm-ml-case-studies](https://github.com/themanojdesai/genai-llm-ml-case-studies) | 1,707 | 2025-06-21 (pushed) | "500+ real-world ML & LLM system design case studies from 100+ companies" | Links to company engineering blogs | LLM and ML system design in production | Good free system-design reading list |

### Cited findings: newer FDE and agent-focused repos (2025-2026)
- [amitshekhariitbhu/forward-deployed-engineer-roadmap](https://github.com/amitshekhariitbhu/forward-deployed-engineer-roadmap): 1,213 stars, committed 2026-12-05. Step-by-step FDE roadmap that covers MCP, agents and evals, with "Step 14: Prepare for Forward Deployed Engineer Interviews". It says "FDE interviews usually test three things" (from the README).
- [pierpaolo28/Awesome-FDE-Roadmap](https://github.com/pierpaolo28/Awesome-FDE-Roadmap): 1,650 stars, last commit 2026-09-13. Roadmap covering AI agents and enterprise data architecture.
- [calmrocks/ai-engineer-notebooks](https://github.com/calmrocks/ai-engineer-notebooks): 773 stars, pushed 2026-11-28. "Hands-on, framework-free Colab notebooks for the AI Engineer / Forward Deployed Engineer (FDE) skill set". Free and runnable in Colab, which suits a free phone or browser setup.
- [global-fde/awesome-fde-resources](https://github.com/global-fde/awesome-fde-resources): 359 stars, pushed 2026-08-04. Curated FDE resources.
- Chinese-language FDE knowledge bases: [xdash/FDE-the-Guidance-Book-of-Forward-Deployed-Engineer](https://github.com/xdash/FDE-the-Guidance-Book-of-Forward-Deployed-Engineer) (5,772 stars) and [VanGong1999/FDE](https://github.com/VanGong1999/FDE) (491 stars; covers RAG, agents, LLM system design, Palantir Ontology and interviews).
- Small agent-focused repos: [harshabolla/genai-agentic-ai-interview-questions](https://github.com/harshabolla/genai-agentic-ai-interview-questions) (29 stars; 133 questions on GenAI, agents, RAG and LangGraph; pushed 2026-11-22) and [spawn08/agentic-ai-interview-kit](https://github.com/spawn08/agentic-ai-interview-kit) (12 stars). A GitHub search for "MCP interview questions" found only one repo, with 0 stars.
- [TensorTonic/llm-interview-questions](https://github.com/TensorTonic/llm-interview-questions) (41 stars, pushed 2026-11-10) has transformer questions with practice problems. [shanselman/LLMStudyGuide](https://github.com/shanselman/LLMStudyGuide) (25 stars) is an interactive study guide with 50 Q&As and progress tracking.

### Inferences
- For this learner, the best free core set is amitshekhariitbhu (breadth and freshness), KalyanKS LLM and RAG hubs (free written answers on fundamentals), and alirezadir/AIMLInterviews (system-design method). The FDE roadmap repos can serve as the applied layer.
- No repo has quiz-style questions with explained correct and incorrect choices. The project's own lesson and quiz format would add value over these lists, which are mostly a question followed by a link.
- High star counts track age and marketing more than answer quality. Several popular repos are funnels to paid books or courses (llmgenai, KalyanKS book, Devinterview, coaching links in alirezadir and ombharatiya).

### Gaps
- I did not verify the quality of individual answers, the question count in Huyen's book, or ombharatiya's "1,254 worked answers" claim.
- I could not find out whether devinterview.io answers are free.
- The "last commit" for themanojdesai and calmrocks is the API's `pushed_at` value, not an inspected commit.

## 2. What is a forward deployed engineer, and which rounds do FDE and AI engineer interviews include?

### Takeaway
An FDE is a software engineer who embeds with a customer to build the "last mile" that gets a platform or model into production. Palantir created the role ("Delta"), and since 2025 frontier labs and AI startups have adopted it widely. No company publishes its loop. Third-party guides agree on a common shape: recruiter screen, coding, a take-home or build exercise, an LLM technical deep dive or system design, an ambiguous customer decomposition or case round (reported as the most heavily weighted), and behavioral. Evals are repeatedly named as the topic where candidates fail.

### Cited findings: definition and origin
- An FDE is "a software engineer who alternates between working embedded with customer teams and working with core product engineering teams". The role was "created at data mining giant Palantir in the early 2010s, and was named 'Delta.'" Until about 2016, "Palantir had more FDEs than it had 'normal' software engineers." Palantir's own wording is quoted: "Deltas (Forward Deployed Software Engineers) deploy our software platforms to customers." — [The Pragmatic Engineer, "Forward deployed engineers" (2025-08-12, updated 2026; made free Nov 2026)](https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers)
- FDE job listings rose about 4x in 12 months (Pragmatic Engineer, citing Lenny's Newsletter). Companies named as hiring include OpenAI, Ramp, Palantir, Commure, Salesforce, Lindy, Gecko Robotics, Sierra, Scale AI and Windsurf. — [Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers)
- OpenAI's FDE team, led by Colin Jarvis, started with two people and grew past ten. "We write the code on the customer's infrastructure and use their tooling to deliver a working solution." Projects run in three phases: scoping, validation and delivery. — [Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers)
- Counterpoint: one Pragmatic Engineer piece argues that many engineers avoid the role because it is closer to solutions engineering than software development. — [Is the FDE role becoming less desirable?](https://newsletter.pragmaticengineer.com/p/is-the-fde-role-becoming-less-desirable). First Round Review defines the FDE as one who "embeds directly with a customer to build the 'last mile'". — [First Round Review](https://review.firstround.com/so-you-want-to-hire-a-forward-deployed-engineer/). Latent Space notes the title has been stretched to roles such as "forward deployed sales engineer". — [Latent Space](https://latent.space/p/forward-deployed-engineer-best-practices/)
- Palantir's careers board has a "Delta" team filter with roles such as "Forward Deployed Software Engineer" and "Forward Deployed AI Engineer". — [Palantir Lever, Delta team](https://jobs.lever.co/palantir/?team=Delta); [Forward Deployed AI Engineer posting](https://jobs.lever.co/palantir/ff1029bd-bb6d-4d78-a03e-5f9744d0b798). Palantir's "Dev versus Delta" blog post (blog.palantir.com/dev-versus-delta-demystifying-engineering-roles-at-palantir-ad44c2a6e87) could not be fetched. Secondary summaries describe it as Dev = "one capability, many customers" and Delta = "one customer, many capabilities". — [Oxagile summary (secondary)](https://www.oxagile.com/article/forward-deployed-palantir-style/). The "Echo" label (deployment or strategist counterpart) rests on a third-party listing and is **unconfirmed**. — [Teal listing](https://www.tealhq.com/job/forward-deployed-engineer-delta_7ea1a6ecbdc43b1b88a02c14a84a72c7f1bd3)

### Cited findings: official job postings (what the role asks for)
- **OpenAI FDE (SF), official.** Responsibilities: "Own technical delivery across multiple deployments from first prototype to stable production", "Embed closely with customer teams", and "Contribute directly in the code". Requirements: "5+ years of engineering or technical deployment experience that includes customer-facing work", "Have built or deployed systems powered by LLMs or generative models", and "production-grade code across frontend and backend using Python, JavaScript". Success is measured through "eval-driven feedback that changes product and model roadmaps". Pay: "$185K – $300K + Offers Equity". No interview process is described. — [openai.com/careers FDE SF](https://openai.com/careers/forward-deployed-engineer-(fde)-sf-san-francisco/). OpenAI also posts FDE roles in NYC, London and Sydney, an FDE AI Infra variant, and senior "Deployment Lead" roles. — [OpenAI careers search results](https://openai.com/careers/forward-deployed-engineer-(fde)-ai-infra-sf-san-francisco/)
- **Anthropic "Forward Deployed Engineer, Applied AI".** Works with strategic customers to deploy Claude-based solutions. Locations include SF, NYC, Seattle, Boston, DC and London. Search snippets show a requirement of "4+ years of experience in a technical, customer facing role or as a Software Engineer with consulting experience", with a preference for vertical experience (financial services, healthcare and life sciences). The Greenhouse pages I fetched returned the job index, not the posting, so these details are **from snippets and aggregators**. — [Anthropic careers job 4985877008](https://www.anthropic.com/careers/jobs/4985877008); [Built In copy](https://builtin.com/job/forward-deployed-engineer/7698230)

### Cited findings: interview rounds (anecdotal or third-party unless marked)
- Common FDE loop as summarized by one prep site (cites Exponent and DataInterview):
  1. Recruiter screen ("Why FDE, not SWE?").
  2. Take-home of about 3-5 hours (build an agent over documents, an extraction pipeline or a support-triage workflow, with a write-up of trade-offs).
  3. Technical deep dive (how to evaluate an agent; fine-tune vs. prompt vs. RAG; preventing hallucinations; cost and latency at 100k runs per day).
  4. Customer case study: a role-played vague problem, such as automating 38,000 support tickets a month, worked through over 45-60 minutes. The site says this round carries about 30% of the weight and has about a 40% pass rate.
  5. Behavioral.

  The site also claims evals are "the single most common reason candidates fail final rounds" at OpenAI and Anthropic, but cites no source for it. — [A10X FDE interview questions (2026, anecdotal)](https://a10x.dev/blog/forward-deployed-engineer-interview-questions)
- Other 2026 guides describe a similar loop that places the decomposition round between system design and client role-play. They repeat the "~40% pass, ~30% weight" figures, which suggests a shared, unverified origin. Palantir popularized the "decomposition" name and does not publish its loop. — [Aced (formerly Exponent) FDE guide](https://www.aced.io/blog/forward-deployed-engineer-interview-the-definitive-2026-guide-fde); [Harvard FAS career services repost](https://careerservices.fas.harvard.edu/blog/2026/08/01/forward-deployed-engineer-interview-the-definitive-2026-guide-fde/); [DesignGurus](https://www.designgurus.io/answers/detail/what-is-the-forward-deployed-engineer-interview-process-like-round-by-round)
- Anthropic loop "as publicly reported" (anecdotal compilation):
  - Recruiter screen of about 30 minutes, then a CodeSignal-style practical coding assessment of 70-90 minutes, "one practical problem in ~4 progressive levels".
  - Virtual onsite of about five rounds: project deep dive, coding, system design, and a values and culture round.
  - "Some MLE loops now include an AI-collaboration round where Claude is provided and you are graded on how you direct and verify it."
  - Reported coding prompts: an in-memory database with TTL, a rate limiter whose requirements change mid-interview, Python for 50,000 LLM calls under 429 errors and concurrency limits, and SQL.
  - Applied and FDE prompt: "An enterprise customer says 'Claude hallucinates too much' in their RAG-based knowledge assistant... What happens in the first 48 hours?"

  — [pallavi-shekhar company-wise repo, Anthropic section](https://github.com/pallavi-shekhar/ai-engineering-interview-questions-company-wise)
- Palantir Delta loop details come mostly from Blind threads, for example on being moved into the Delta loop and on how hard it is to switch from Delta to Dev internally. These are **anecdotal**. — [Blind: pushed into delta loop](https://www.teamblind.com/post/palantir-pushed-into-delta-loop-2nhumyrn); [Blind: Delta questions](https://www.teamblind.com/post/palantir-forward-deployed-engineers-deltas-questions-t77jefma)
- Ramp's FDE hiring priorities: "drive and work ethic, engineering fundamentals, and customer empathy with strong communication". Palantir hires FDEs with about one year of post-college experience, while Ramp prefers 5+ years for senior roles. — [Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers)

### Inferences
- What sets FDE interviews apart from AI engineer interviews is the customer decomposition or case round and a heavier weight on communication. The technical core overlaps heavily: RAG, agents, evals, and cost and latency trade-offs.
- Coding at frontier labs is reportedly practical and incremental, with growing specs and concurrency or API-retry code, rather than LeetCode puzzles. Being able to write robust async LLM batch code is a concrete skill to practice.
- The reported AI-collaboration round (directing and verifying a model during the interview) matches the curriculum's harness and agent units. It is anecdotal.

### Gaps
- I found no official interview guide from Palantir, OpenAI, Anthropic, Scale AI, Databricks, Sierra or Decagon describing the FDE loop. I did not fetch loop details specific to Scale, Databricks, Sierra or Decagon.
- I did not retrieve Anthropic's official candidate guidance on AI use during applications.
- The pass-rate and weight figures cannot be traced to primary data.

## 3. Are there free resources for LLM and GenAI system-design interviews?

### Takeaway
Free options exist but are scattered: GitHub case-study collections, the system-design sections of the free question repos, alirezadir's guide, and ByteByteGo's free newsletter. The structured GenAI system design books and courses (ByteByteGo's GenAI System Design Interview, Educative) are mostly paid, with free previews.

### Cited findings
- ByteByteGo has a "GenAI System Design Interview" course or book aimed at "ML engineers and data scientists". The search did not confirm a free tier. — [ByteByteGo course intro](https://bytebytego.com/courses/genai-system-design-interview/introduction-and-overview). Its free newsletter offers a 158-page general system design PDF and AI engineering lessons. — [ByteByteGo newsletter](https://newsletter.bytebytego.com/learn-ai-systems-design)
- Educative's "Generative AI System Design" course has some free lessons (one listing says 9, another 14) and a "6-step framework". — [Educative](https://www.educative.io/courses/generative-ai-system-design)
- Free GitHub material:
  - [themanojdesai/genai-llm-ml-case-studies](https://github.com/themanojdesai/genai-llm-ml-case-studies): 1,707 stars, 500+ case studies.
  - [neurarch-ai/awesome-llm-system-design](https://github.com/neurarch-ai/awesome-llm-system-design): 39 stars; covers "RAG, KV cache, agents, serving, evals, guardrails".
  - [SaqlainXoas/llm-system-patterns](https://github.com/SaqlainXoas/llm-system-patterns): 47 stars; hybrid search, reranking, LLM-as-judge.
  - [landedjobs/ai-system-design-interview](https://github.com/landedjobs/ai-system-design-interview): 4 stars; "15 worked LLM and GenAI system design interview answers: RAG at scale, agents, MCP, inference serving, LLM gateways".
  - [alirezadir/AIMLInterviews](https://github.com/alirezadir/AIMLInterviews): GenAI system design content added in 2026.
- AI System Design sections in the free question repos:
  - amitshekhariitbhu has an "AI System Design" section (README lines 558-622). — [repo](https://github.com/amitshekhariitbhu/ai-engineering-interview-questions)
  - pallavi-shekhar has company-specific design prompts, for example "Design the Claude chat service" and "Design APIs for developers to access Anthropic's models securely and efficiently" (anecdotal). — [repo](https://github.com/pallavi-shekhar/ai-engineering-interview-questions-company-wise)

### Inferences
- A free path: learn the method from alirezadir, then work through amitshekhariitbhu's design questions, checking answers against the case studies in themanojdesai. Paid ByteByteGo or Educative material is optional.

### Gaps
- I did not verify whether the ByteByteGo GenAI book has a free chapter. Small repos (landedjobs, neurarch) were not checked for quality.

## 4. Which concrete question themes come up most often?

### Takeaway
Across repos and guides, the same themes recur:
- Transformer and attention internals.
- Tokenization and the KV cache.
- RAG design and evaluation.
- RAG vs. fine-tuning vs. prompting.
- Reducing hallucinations.
- Evaluating LLM and agent systems (including LLM-as-judge).
- Cost and latency trade-offs (batching, caching, quantization).
- Agent design with tools, memory and the harness.
- MCP vs. a plain API.
- Prompt injection defenses for tool-using agents.
- Practical concurrency and retry coding.
- Customer-scenario decomposition (for FDEs).

### Cited findings
- Fundamentals: "Explain how self-attention is computed... step by step", "computational complexity of self-attention", "how KV Cache accelerates LLM inference", "why subword tokenization", "why transformers use positional embeddings". — [KalyanKS LLM hub](https://github.com/KalyanKS-NLP/LLM-Interview-Questions-and-Answers-Hub)
- Topic sections that recur across repos: RAG, chunking, embeddings, vector database internals, SFT, RLHF/DPO, "Evaluation of LLM System", "Hallucination Control Techniques", deployment, agents and "Prompt Hacking". — [llmgenai](https://github.com/llmgenai/LLMInterviewQuestions); the same pattern appears in [amitshekhariitbhu](https://github.com/amitshekhariitbhu/ai-engineering-interview-questions), which adds MCP, "Harness Engineering", ReAct and agent memory.
- Common cross-company categories: LLM internals; inference, serving and GPU performance; RAG and retrieval; agents and tool use; fine-tuning and post-training; evaluation and observability; safety and security; multimodal and voice; AI system design; coding. — [pallavi-shekhar](https://github.com/pallavi-shekhar/ai-engineering-interview-questions-company-wise)
- Agent and harness prompts: "What matters more for an agentic coding tool like Claude Code: the model or the harness? Design the loop" and "Design the tool surface for a coding agent". Security prompt: an email agent that can reply and search internal docs, "Walk me through the prompt-injection attack surface and your defences" (anecdotal, attributed to Anthropic). — [pallavi-shekhar](https://github.com/pallavi-shekhar/ai-engineering-interview-questions-company-wise)
- FDE technical deep-dive themes: agent evaluation; fine-tune vs. prompt vs. RAG; hallucination prevention; cost and latency at 100k runs per day. Case themes: large-scale ticket automation. — [A10X (anecdotal)](https://a10x.dev/blog/forward-deployed-engineer-interview-questions)
- Production coding theme: running an LLM over 50,000 documents with about 100 concurrent requests, 429 errors and timeouts. — [pallavi-shekhar](https://github.com/pallavi-shekhar/ai-engineering-interview-questions-company-wise)

### Inferences
- Approximate frequency across the sources reviewed:
  1. RAG design and evaluation.
  2. Hallucination reduction.
  3. Evals.
  4. Attention and transformer internals.
  5. RAG vs. fine-tuning.
  6. Agent and tool design.
  7. Cost and latency.
  8. Prompt injection.
  9. MCP.

  MCP appears in the 2026 repos (23 README mentions in amitshekhariitbhu, 9 in pallavi-shekhar) but not in the 2024-early 2025 repos (0 in KalyanKS, llmgenai and Devinterview). It is a newer topic but now expected.
- These themes map closely onto the curriculum in AGENTS.md:
  - Units 2-3 cover attention, tokens and the KV cache.
  - Unit 7 covers RAG.
  - Units 8-9 cover the harness, agents and MCP.
  - Unit 11 covers prompt injection.
  - Unit 12 covers evals.
  - Unit 13 covers fine-tuning.

  Interview-style "explain/compare/design" questions could be tagged onto those lessons.

### Gaps
- I found no quantitative survey of question frequency. The ordering above is my synthesis of repo contents and prep guides, not measured data.
- I did not use Reddit or Glassdoor summaries directly, so first-hand candidate accounts are thin.
