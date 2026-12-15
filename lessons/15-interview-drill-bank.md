---
id: 15-interview-drill-bank
group: 0
title: "Interview drill bank (AI engineer and FDE)"
status: draft
reviewed: 2026-12-06
sources:
  - name: amitshekhariitbhu/ai-engineering-interview-questions (≈630 questions incl. MCP, harness, agents)
    url: https://github.com/amitshekhariitbhu/ai-engineering-interview-questions
    version: checked 2026-12-05
  - name: pallavi-shekhar/ai-engineering-interview-questions-company-wise (company sections, reported loops, FDE scenarios)
    url: https://github.com/pallavi-shekhar/ai-engineering-interview-questions-company-wise
    version: checked 2026-12-05
  - name: KalyanKS-NLP, LLM Interview Questions and Answers Hub
    url: https://github.com/KalyanKS-NLP/LLM-Interview-Questions-and-Answers-Hub
    version: checked 2026-12-05
  - name: alirezadir/AIMLInterviews (formerly Machine-Learning-Interviews; GenAI system design)
    url: https://github.com/alirezadir/AIMLInterviews
    version: checked 2026-12-05
  - name: The Pragmatic Engineer on FDEs; third-party FDE interview guides (anecdotal, e.g. Aced/Exponent)
    url: https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers
    version: 2025–2026
---

# Lesson 15: Interview drill bank

You don't need to open any link above. This is a mixed bank of the
interview questions that come up most across public AI-engineer and FDE
question banks, with **model answers written to match lessons 01–14**. Use it
for mixed practice once you've studied the lessons.

**Short on time (10 minutes)?** Read section A and any 3 questions, then close the lesson and explain out loud your answers out loud, then compare them with the model answers.

## Guide for NotebookLM (how to use this source)

Follow the course rules in source 00. For this source:
- **Primary use: chat "Interview me" mode.** Ask one question at a time from
  this bank, mixing sections randomly, wait for the learner's answer, score
  it 1–5 against the model answer, say what was missing, give a better short
  version, and every 3rd question ask a deeper follow-up. Point to the lesson
  number for review when the learner struggles.
- **Quizzes:** draw scenario and code questions from sections D, F and G.
- **Audio Overview (Deep Dive):** a "mock interview" episode. One host plays
  the interviewer and the other the candidate, with pauses for the listener
  to answer first. Then the host gives the model answer.
- **Customize text for Audio:** *"Mock interview using source 15. The
  interviewer asks a question, pauses, the candidate answers well, and the
  interviewer adds the follow-up a real interviewer would ask. Mix
  fundamentals, RAG, agents/MCP, evals, safety and an FDE scenario."*

---

## How answers are scored (for the tutor and for you)

Score the *thinking*, not the wording. Credit a good answer in the
learner's own words.
- **5:** names what to check first, distinguishes at least two plausible
  causes, proposes a concrete check that separates them, and mentions a
  trade-off or a metric.
- **4:** a correct and structured answer, but missing the separating check or
  the trade-off.
- **3:** correct ideas, but unordered, or only one cause considered.
- **2:** partly correct, with a key misconception (for example "fine-tune to
  add facts").
- **1:** off-topic or wrong.

**Example: "The RAG bot gave a wrong answer. What do you do?"**
- **A 5 answer:** "First I'd look at the trace for that query: which chunks
  were retrieved. Two possibilities: the right passage wasn't retrieved
  (retrieval), or it was there and the model ignored or misread it
  (generation). The check: if the right passage is in the retrieved
  context, it's generation; if not, it's retrieval. Then I'd add the case to
  the eval set and measure hit rate, recall and faithfulness before and
  after the fix."
- **A 3 answer:** "I'd improve the prompt and maybe use a better model."
  (No diagnosis; it may fix the wrong layer.)

**Second attempt.** For selected questions the tutor asks for your answer,
changes one constraint ("now the policy changes weekly"), and asks you to
revise before showing the model answer.

---

## A. What the interview loops look like (reported, not official)

No company publishes its loop. Public write-ups (treat them as anecdotal)
describe a common FDE / applied AI shape:
1. **Recruiter screen:** motivation, background, communication.
2. **Coding:** usually **practical, not puzzle-style**: build something
   incrementally while requirements change (for example a rate limiter, a
   cache with expiry, or code that makes thousands of LLM calls under rate
   limits and errors).
3. **Take-home or build exercise** (often 3–5 hours): for example an agent or
   RAG system over documents, or a triage workflow, with a write-up of
   trade-offs. Include evals.
4. **LLM technical deep dive / system design:** design a RAG or agent system
   end to end (lesson 11's framework).
5. **Customer scenario / decomposition round:** an ambiguous business
   problem. Reported as heavily weighted for FDEs. Discovery first (lesson 11).
6. **Behavioral:** STAR stories about ownership, conflict, ambiguity and
   failure.

Across sources, **evals** are repeatedly named as the topic where candidates
are weakest. Be strong there (lesson 06).

---

## B. Fundamentals (lessons 01, 02, 12)

**B1. What happens when you send a prompt to an LLM?**
→ Tokenize → token IDs → embeddings → transformer layers with attention →
logits → softmax → sampling (temperature, top-p) → decode → append → repeat
until stop. Prefill reads the prompt in parallel; decode generates token by
token; streaming sends tokens as they're made. *(Lesson 02.)*

**B2. Why subword tokenization (BPE) instead of words or characters?**
→ Words: the vocabulary would be huge and unknown words would break.
Characters: sequences too long and inefficient. BPE balances the two: common
words become single tokens, rare words split into pieces, and byte fallback
means nothing is ever unknown. Downsides: letter-level tasks and arithmetic
are awkward, and non-English text costs more tokens. *(Lesson 02.)*

**B3. Explain self-attention step by step. What's its complexity?**
→ Each token makes a query, key and value. Query·key dot products, scaled by
√d and passed through a softmax, give weights. The output is the weighted sum
of values. Multi-head runs this in parallel for different relationships.
Causal masking in decoders. Compute and memory grow **quadratically** with
sequence length (every token attends to every token). *(Lesson 12.)*

**B4. What is the KV cache and why does it matter?**
→ During generation, keys and values for past tokens are stored, so each new
token computes attention only for itself against the cache, avoiding
recomputing the whole sequence. It makes decoding fast, but uses memory that
grows with context length × concurrent requests. That's key to serving costs,
and prompt caching reuses it across requests. *(Lessons 02, 09.)*

**B5. Why do transformers need positional information?**
→ Attention itself is order-agnostic: it treats the input as a set.
Positional encodings or embeddings (absolute, or relative/rotary variants)
inject word order so "dog bites man" ≠ "man bites dog". *(Lesson 12.)*

**B6. Temperature vs top-p; does temperature 0 guarantee determinism?**
→ Temperature scales logits (low = focused, high = diverse). Top-p samples
from the smallest set reaching cumulative probability p. Tune one, not both.
Temperature 0 approaches greedy decoding but isn't perfectly deterministic,
because of GPU numerics and batching. *(Lesson 02.)*

**B7. Pretraining vs post-training (SFT, RLHF/DPO, RL for reasoning)?**
→ Pretraining = next-token prediction on huge corpora, giving a base model
with knowledge and skills. Post-training: SFT on ideal conversations,
preference optimization (RLHF with a reward model, or DPO directly), and RL
on verifiable tasks for reasoning models. Knowledge mostly comes from
pretraining (with a cutoff); behaviour from post-training. *(Lesson 12.)*

**B8. Precision vs recall, with an example of when each matters.**
→ Precision = flagged positives that are correct; recall = actual positives
caught. Recall for fraud and medical screening; precision for spam filtering
or blocking payments. Accuracy misleads with imbalanced classes. *(Lesson
12.)*

---

## C. Prompting, structured output, tools (lesson 03)

**C1. Who executes a function call?**
→ The application. The model emits a structured tool-use request (name +
JSON arguments). The app validates it, checks permissions, executes it with
its own credentials, and returns a tool result. The model never touches the
API.

**C2. How do you get reliable JSON?**
→ Structured outputs or strict mode, or a tool input schema (constrained
decoding), then validate in code (types plus business rules), retry with the
error, and evaluate field accuracy. Schema-valid ≠ correct.

**C3. How do you reduce hallucinations?** (top-3 most common question)
→ Ground with retrieval or tools. Instruct "answer only from the provided
sources; say you don't know otherwise". Require citations and validate them.
Lower temperature for factual tasks. Break complex tasks into steps. Use
verification (a judge or checks) and human review for high stakes. Measure
faithfulness with evals. *(Lessons 03, 05, 06.)*

**C4. What is prompt caching and how do you design for it?**
→ Reuse of computed state for an identical prefix. Put stable content first
(system prompt, tools, documents) and variable content last. A dynamic value
early on breaks the cache.

---

## D. RAG and embeddings (lessons 04, 05)

**D1. Design a RAG system for internal documents.** (most common design
question)
→ Ingestion (parsing incl. PDFs and OCR, cleaning, structure-aware chunking
plus context, metadata incl. permissions, versioning) → embeddings and index
(hybrid) → query rewriting → retrieval with permission filters → reranking →
grounded prompt with citations and an "I don't know" path → citation
validation → evals (recall@k, faithfulness) → monitoring and re-indexing.

**D2. A RAG answer is wrong. Retrieval or generation? How do you tell?**
→ Check whether the correct information was in the retrieved context. If not,
it's retrieval (ingestion, staleness, chunking, query, filters, ranking). If
yes, it's generation (prompt, noise, conflicts, reasoning). Measure hit rate@k
(found at least one relevant chunk), recall@k (found all the needed chunks)
and faithfulness separately.

**D3. Chunk size trade-offs?**
→ Small = precise but context-poor; large = context-rich but blurry and
token-heavy. Use structure-aware chunks of a few hundred tokens with overlap,
contextual chunk headers, and tune on a retrieval eval.

**D4. Why rerank? Bi-encoder vs cross-encoder?**
→ A bi-encoder embeds the query and document separately (fast, coarse). A
cross-encoder reads them together (accurate, slow). Retrieve 30–50, rerank to
3–8.

**D5. Hybrid search: why?**
→ BM25 catches exact terms (IDs, names, codes); vectors catch meaning. Fuse
with reciprocal rank fusion.

**D6. HNSW in one minute?**
→ A layered proximity graph: sparse "highway" layers on top, dense local
layers below. A search descends greedily from coarse to fine. Fast, high
recall, memory-heavy. Tune `ef_search` for the recall/latency trade-off.

**D7. RAG vs fine-tuning vs long context?**
→ RAG for knowledge (fresh, private, citable, permissioned); fine-tuning for
behaviour, format, style or a smaller model; long context for one-off
whole-document tasks. Prompt first.

---

## E. Evals and observability (lesson 06)

**E1. How do you know your LLM system works?**
→ Error analysis on real traces → failure taxonomy → eval set (real + edge +
adversarial cases) → graders (code first, a calibrated LLM judge for fuzzy
qualities, humans for high stakes) → CI regression gates → production
tracing, monitoring and feedback → new failures become eval cases.

**E2. LLM-as-judge pitfalls and fixes?**
→ Position, verbosity and self-preference biases, and noisy rubrics. Fix with
one criterion per judge, binary verdicts with reasoning first, swapped order
in pairwise comparisons, a different model family, and calibration against
human labels (check both how many failures it catches and how many good
outputs it passes).

**E3. How do you evaluate an agent?**
→ Task success (end state), tool-call accuracy, trajectory efficiency
(steps, tokens, cost, latency), safety (forbidden actions, approvals), and
multiple runs per task for a pass rate.

**E4. What do you log in production?**
→ Full traces: inputs and outputs (PII-handled), prompt and model versions,
parameters, retrieval results, tool calls, tokens, cost, latency (TTFT),
stop reasons, errors and retries, a pseudonymous user ID, and feedback.

---

## F. Agents, harness, MCP (lessons 07, 08)

**F1. What matters more for a coding agent like Claude Code: the model or the
harness? Design the loop.**
→ Both. The model sets the ceiling, and the harness determines how much of it
you get. The loop: instruction files and context → tools (read, search,
edit, shell, tests) with permissions → execute in a sandbox → feed results
back (with compaction) → verify with tests → stop on done, budget or limits
→ summarise for human review. Good tool design, context management and test
feedback often matter as much as model upgrades.

**F2. Design the tool surface for a coding agent.**
→ Few, distinct tools: search (grep/semantic), read file (with ranges), edit
(precise replace or patch), run command (sandboxed, with timeouts,
approval for risky ones), run tests, and web fetch if needed. Clear
descriptions, token-efficient outputs (truncate large outputs, paginate),
errors returned in a helpful way, and a permission level per tool.

**F3. Workflow vs agent?**
→ Workflow if the steps are known (cheaper, testable). Agent only when the
path depends on what's discovered and errors can be caught. Remember the
compounding errors: 0.95²⁰ ≈ 36%.

**F4. MCP vs API?**
→ An API is a service-specific contract coded at build time. MCP is an open
protocol for AI apps to discover and use tools, resources and prompts from
servers at runtime (host → one client per server → server). The server often
wraps an API. Integrations go from M×N to M+N. The host executes tool calls
through the server.

**F5. MCP transports and when to use each?**
→ stdio for local servers launched by the host; Streamable HTTP for remote,
multi-client servers with OAuth. As of the 2026-07-28 spec the protocol is
stateless (version and capabilities per request, `server/discover`), and roots
and sampling are deprecated.

**F6. How do you manage context in a long-running agent?**
→ Compaction, clearing old tool results, external notes and progress files,
just-in-time retrieval, sub-agents with isolated contexts returning summaries,
and a stable prefix for caching.

**F7. Agent stop conditions and safeguards?**
→ Final answer, max steps, token or cost budget, time limit, loop detection,
retries only for transient errors (backoff + jitter + caps + idempotency),
permission checks, human approval for risky actions, sandboxing, tracing and
escalation.

---

## G. Safety and security (lesson 10)

**G1. An email agent can reply to emails and search internal docs. Walk
through the prompt-injection attack surface and your defences.**
→ Attack surface: incoming email bodies and attachments (indirect
injection), retrieved internal docs (poisoned content), tool results, and
the user's own prompts. This is the lethal trifecta: private docs + untrusted
email + the ability to send email. Defences: human approval (or allow-listed
recipients) for outbound replies, especially after reading untrusted
content; no external links or images in drafts; least-privilege doc access
per user; untrusted content marked as data; output checks for sensitive data;
logging and alerts; and an injection test suite in CI.

**G2. Name OWASP LLM risks with controls.**
→ Prompt injection (layered controls), sensitive info disclosure (redaction,
access control), improper output handling (sanitise before SQL, shell or
HTML), excessive agency (minimal tools, approvals), system prompt leakage
(no secrets in prompts), vector weaknesses (tenant filters), unbounded
consumption (budgets, rate limits), misinformation (grounding, review).

**G3. How do you handle PII?**
→ Minimise, redact or mask in logs and prompts, enforce per-user access,
retention and deletion, check provider data terms, and use salted-hash
pseudonymous user IDs.

---

## H. Serving, cost, models (lesson 09)

**H1. Cost and latency at 100k runs per day: how do you optimise?**
→ Measure the token breakdown first. Route by difficulty (cascades), cache the
prompt prefix, retrieve instead of stuffing, cap outputs and thinking budgets,
use batch APIs for offline work, stream for perceived latency, parallelise
independent calls, consider distillation or fine-tuning a small model, and
self-host only at high steady volume or under data constraints. Track cost per
successful task.

**H2. How much GPU memory for a 70B model?**
→ ~140 GB of weights at FP16 (2 bytes per parameter), ~35–40 GB at 4-bit,
plus the KV cache (grows with context × concurrency) and overhead. Use
quantization, tensor parallelism, vLLM (PagedAttention, continuous batching).

**H3. Open-weight vs open-source vs proprietary?**
→ Weights downloadable under a licence (possibly restrictive) vs fully open
(code + data info + permissive terms) vs API-only. This affects privacy,
self-hosting, commercial rights and ops burden.

---

## I. Practical coding drills (practise on a laptop)

**I1. Run 50,000 LLM calls with at most 100 in flight, handling 429s and
timeouts.**

```python
import asyncio, random

sem = asyncio.Semaphore(100)                      # max 100 concurrent requests

async def call_one(item, max_attempts=6):
    async with sem:
        for attempt in range(max_attempts):
            try:
                return await asyncio.wait_for(llm_async(item), timeout=60)
            except (RateLimitError, ServerError, asyncio.TimeoutError) as e:
                if attempt == max_attempts - 1:
                    return {"item": item, "error": repr(e)}           # record, don't crash the batch
                wait = getattr(e, "retry_after", None) or min(60, 2 ** attempt)
                await asyncio.sleep(wait + random.uniform(0, 1))      # backoff + jitter

async def run_all(items):
    return await asyncio.gather(*(call_one(i) for i in items))
```

**What to say:** a semaphore caps concurrency; only transient errors are
retried, with exponential backoff, jitter and `retry-after`; there are
timeouts per call; failures are recorded rather than crashing the whole job;
results are checkpointed to disk so the job can resume. Mention the
provider's **batch API** as the cheaper option when results aren't urgent.

**I2. Implement a rate limiter (token bucket).** Requirements often change
mid-interview (per user, burst size, multiple limits).

```python
import time

class TokenBucket:
    def __init__(self, rate_per_sec, capacity):
        self.rate, self.capacity = rate_per_sec, capacity
        self.tokens, self.last = capacity, time.monotonic()

    def allow(self, cost=1):
        now = time.monotonic()
        self.tokens = min(self.capacity, self.tokens + (now - self.last) * self.rate)
        self.last = now
        if self.tokens >= cost:
            self.tokens -= cost
            return True
        return False
```

**What to say:** tokens refill continuously at `rate` up to `capacity`
(allowing bursts); each request spends tokens. Extensions: a dict of buckets
per user, `cost` = estimated LLM tokens for token-based limits, thread or
async safety with a lock, and a distributed version with Redis.

**I3. An in-memory cache with TTL (time-to-live).** Store `(value,
expires_at)`, check expiry on read, add lazy or periodic cleanup, then extend
to LRU eviction with max size (for example `OrderedDict`). This is useful for
caching LLM responses or embeddings.

**I4. Write a minimal agent loop with a tool, a step limit and a budget.**
(Lessons 07, 08 code.)

**I5. Compute hit rate@k, recall@k and MRR from a list of results.** (Lesson
06.) Example: a question needs passages {A, B, C}; the top 5 is [X, A, Y, Z, W].
Hit@5 = 1, recall@5 = 1/3, reciprocal rank = 1/2.

---

## J. FDE customer scenarios (practise with the chat's "FDE scenario" mode)

Answer each with **discovery questions → restated goal and metric → evidence-based
diagnosis → phased plan → risks → communication**:

1. "Our RAG bot hallucinates. You have 48 hours." *(Worked answer in lesson 11.)*
2. "We get 30,000 support tickets a month. Automate as much as possible."
3. "Our sales team wants an AI that writes proposals from past deals."
4. "Legal wants contract review, but nothing can leave our network."
5. "The pilot hit its accuracy target, but nobody uses it."
6. "Our agent costs $4 per conversation; leadership wants $0.40."
7. "The CISO is blocking launch over prompt injection concerns."
8. "Leadership asks for 'an accuracy number' before approving rollout."

**Example strong opening (scenario 2):** "Before automating, I'd like to
understand the mix. What are the top ticket categories by volume, which are
simple and repetitive vs complex, what does a wrong answer cost in each, and
what systems hold the answers? Success might be handling time down 30% and
CSAT flat. I'd start with AI-drafted replies for the two highest-volume,
lowest-risk categories, with agents approving, measure acceptance and
correctness, then expand and consider auto-send where the metrics hold."

---

## K. Behavioral (prepare 5 STAR stories)

Prepare one story each for:
1. **Ownership:** you shipped something end to end.
2. **Ambiguity:** you turned a vague request into a clear plan.
3. **Conflict / pushback:** you disagreed with a stakeholder, using evidence.
4. **Failure:** something broke; what you learned and changed.
5. **Fast learning:** you learned a new domain or technology quickly.

**STAR:** Situation (1–2 sentences) → Task (your responsibility) → Action
(what *you* did, specifically) → Result (numbers if possible, plus what you
learned). Keep each to about 2 minutes.

**Why this company / why FDE?** Connect your motivation (customer impact +
engineering depth) to their products. Read their recent engineering blog
posts before the interview.
