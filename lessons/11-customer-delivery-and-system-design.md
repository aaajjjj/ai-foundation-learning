---
id: 11-customer-delivery-and-system-design
group: 14
title: "Customer delivery and LLM system design (FDE skills)"
status: draft
reviewed: 2026-12-06
sources:
  - name: The Pragmatic Engineer, "Forward deployed engineers"
    url: https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers
    version: 2025
  - name: OpenAI careers, Forward Deployed Engineer postings
    url: https://openai.com/careers/forward-deployed-engineer-(fde)
    version: listings seen 2026-12
  - name: Anthropic careers, Forward Deployed Engineer, Applied AI posting (via search snapshot)
    url: https://www.anthropic.com/careers
    version: 2026
  - name: Chip Huyen, AI Engineering, chapters 1 (planning AI applications) and 10 (architecture and user feedback), free notes in aie-book
    url: https://github.com/chiphuyen/aie-book
    version: repo checked 2026-12-05
  - name: pallavi-shekhar/ai-engineering-interview-questions-company-wise (FDE scenarios, reported loops)
    url: https://github.com/pallavi-shekhar/ai-engineering-interview-questions-company-wise
    version: checked 2026-12-05
  - name: Full Stack Deep Learning, LLM Bootcamp (UX for LLM apps lecture)
    url: https://fullstackdeeplearning.com/llm-bootcamp/
    version: 2023 (principles still current)
---

# Lesson 11: Customer delivery and LLM system design

You don't need to open any link above. This lesson is the whole lesson.
A forward deployed engineer turns a **vague customer wish** into a **working,
measured AI system in production**. This lesson covers the non-model skills
that FDE interviews weight most heavily: discovery, scoping, prototyping,
demos, design docs, field feedback, and the **LLM system design interview**.

**Short on time (10 minutes)?** Read ideas 2–3, then close the lesson and explain out loud five discovery questions you'd ask a customer, and how you'd turn "make support better" into three metrics.

## Guide for NotebookLM (how to use this source)

Follow the course rules in source 00. For this lesson:
- **Video plan (12–15 min):** a hook ("The customer says 'we want AI for our
  support team.' Most engineers start coding. Great FDEs start asking.").
  Show the **delivery timeline** (idea 4: discovery → scoping → spike → eval
  set → pilot → production → expand) and the **10-step system design
  framework** (idea 8) as a reusable checklist graphic. Walk through the
  worked design in idea 9.
- **Quiz focus:** good vs bad discovery questions, turning vague goals into
  metrics, scope trade-offs, demo do's and don'ts, system design steps, and
  AI UX choices. Use scenario questions.
- **Chat mode to promote:** "FDE scenario" role-play (source 00). The tutor
  plays a vague customer.
- **Debate idea:** "Ship a narrow pilot fast vs build the full platform first."
- **Customize text for Video:** *"Teach only lesson 11. Show the delivery
  timeline and the 10-step system design checklist. Walk through the support
  assistant design. End with how to handle a customer scenario interview
  round."*

---

## 1. What a forward deployed engineer does

**Plain English.** An FDE is a software engineer **embedded with customers**,
building the "last mile" that makes AI work in *their* messy environment:
their data, systems, rules and people. Palantir created the role (internally
nicknamed "Delta"). AI companies such as OpenAI and Anthropic, and many AI
startups, now hire FDEs heavily. The Pragmatic Engineer reported FDE job
listings growing several-fold in a year.

**What the postings ask for (2026):** production-grade code (backend and
often frontend), experience building and deploying LLM systems (RAG, agents,
evals), comfort in front of customers, **scoping** ("always be scoping"),
eval-driven development, and the ability to turn field lessons into **reusable
tools, playbooks and product feedback**. Anthropic's posting names concrete
deliverables like MCP servers, sub-agents and skills.

**FDE vs other roles:**
- **vs solutions/sales engineer:** FDEs write production code, not just demos.
- **vs product engineer:** FDEs build for specific customers first, then
  generalise.
- **vs consultant:** FDEs feed what they learn back into the product.

**Check yourself.** What is the FDE's most important output besides the
customer's working system?

**Answer:** Field feedback and reusable assets: patterns, tools, MCP servers,
playbooks and product requests, so the next deployment is faster and the core
product improves.

---

## 2. Discovery: ask before you build

**Plain English.** Customers describe **solutions** ("we want a chatbot")
rather than **problems**. Discovery uncovers the real problem, the
constraints, and what success looks like.

**The discovery question bank:**
- **Problem:** "What's the pain today? Can you show me the current process?
  Where does time or money go?"
- **Users:** "Who will use it? How tech-savvy are they? What do they do right
  before and after this task?"
- **Volume and value:** "How many cases a day? What does one case cost now?
  What's the cost of an error?"
- **Data:** "Where does the knowledge live? What format? How messy? Who
  owns it? Can we access it, and under what rules?"
- **Success:** "If this works perfectly in 3 months, what number changed?"
- **Constraints:** "Security, compliance, data residency, budget, deadlines,
  existing tools we must integrate with?"
- **Risk:** "What must never go wrong? What would make the CISO or legal team
  say no?"
- **Stakeholders:** "Who decides? Who uses it? Who could block it? Who
  maintains it after we leave?"

**Good discovery habits:** watch real users do the task (shadowing), collect
**real examples** (tickets, documents, emails) early, since they become your
eval set, and write down assumptions to confirm.

**Check yourself.** Which is the better first question: "Which LLM do you want
to use?" or "Can you walk me through how your team handles a ticket today?"

**Answer:** The second. Model choice is a later technical decision. Understanding
the current process reveals the real problem, data, users and success
metrics.

---

## 3. Scoping: from vague wish to measurable goal

**Plain English.** Turn "make support better with AI" into a **specific,
measurable, small first step**.

**Define three kinds of metrics:**
- **Business metric:** what the customer cares about (average handling time
  down 30%, first-contact resolution up 10 points, cost per ticket).
- **Quality metric:** how good the AI output is (answer correctness and
  faithfulness ≥ 95% on the eval set; draft acceptance rate by agents).
- **Guardrail metrics:** what must not get worse (zero PII leaks, critical
  error rate < 0.5%, p95 latency < 5 s, cost per ticket < $0.10).

**Scope the first slice narrowly:** one team, one ticket category, one
language, **human in the loop** (AI drafts, humans send). Expand once the
metrics hold.

**Scope vs speed vs quality.** You can't maximise all three. Be explicit with
the customer: "In 4 weeks we can deliver drafted replies for billing tickets
at ≥ 90% acceptance. Adding refunds and Spanish adds 3 weeks."

**Check yourself.** The customer wants "an AI that handles all customer
emails automatically" in 6 weeks. How do you rescope?

**Answer:** Propose a narrow, high-volume, low-risk slice first (for example
drafting replies for order-status emails, with agents approving), with clear
success metrics. Automate fully only after the measured quality and risk
criteria are met, and expand category by category.

---

## 4. The delivery path: prototype to production

```
Week 0–1  DISCOVERY      interviews, shadowing, collect 100+ real examples, access to data
Week 1–2  SPIKE          quick prototype on real data to prove feasibility (and find the hard parts)
Week 2–3  EVAL SET       labelled examples + graders + baseline numbers (lesson 06)
Week 3–6  PILOT          small user group, human in the loop, tracing, weekly error reviews
Week 6+   PRODUCTION     hardening: auth, permissions, monitoring, cost controls, runbooks, handover
Then      EXPAND         more categories/teams; codify reusable pieces
```

**What "production-ready" adds beyond the demo:**
- Authentication and per-user permissions (lesson 10).
- Robust ingestion and re-indexing for *all* their data (lesson 05).
- Error handling, retries, rate limits, timeouts (lesson 09).
- Monitoring, tracing, alerts and cost dashboards (lesson 06).
- Eval suite in CI, and rollback (lessons 06, 10).
- Documentation, a runbook and **handover** to the customer's team, who must
  own and maintain it.

**Check yourself.** The pilot works great with 20 users. What must you verify
before rolling out to 2,000?

**Answer:** Scale and robustness: rate limits and cost at full volume, latency
under load, permissions for all user groups, data coverage beyond the pilot
team's documents, monitoring and alerts, support and incident process, and
evals on the broader query mix.

---

## 5. Demos that build trust

**Do:**
- Use **the customer's real data and real questions**, not toy examples.
- **Tell a story** from their user's point of view: before → after.
- **Show the evidence**: eval numbers, citations, traces.
- **Show limitations honestly** ("here's a case it gets wrong and how we'll
  handle it"). It builds credibility.
- Have a **fallback plan** (recorded video, cached responses) in case live
  calls fail.

**Don't:**
- Cherry-pick only perfect examples without saying so.
- Promise timelines or accuracy you haven't measured.
- Demo features with no path to production.

**Check yourself.** During a live demo, the model gives a wrong answer. What
do you do?

**Answer:** Acknowledge it calmly, open the trace to show *why* (was the
document missing, or the wrong chunk retrieved?), explain how the eval
process catches and fixes this class of error, and add it to the eval set.
Handled well, a failure in a demo can build trust.

---

## 6. Design docs and stakeholder communication

**A one-to-three page design doc:**
1. **Problem and goals:** business metric, users, scope (and explicit
   non-goals).
2. **Success criteria:** quality and guardrail metrics, launch criteria.
3. **Proposed design:** architecture diagram, data flow, model choice and
   why, retrieval and tools, human-in-the-loop points.
4. **Alternatives considered** and why they were rejected.
5. **Risks and mitigations:** security, privacy, failure modes,
   dependencies.
6. **Evaluation plan:** eval set, graders, online metrics.
7. **Rollout plan:** pilot, phases, rollback.
8. **Costs:** per request, per month at the target scale.
9. **Open questions** and decisions needed (with owners).

**Communicating with different stakeholders:**
- **Executives:** business impact, risks, timeline, cost. One page.
- **End users:** what it does for them, how to give feedback, what it won't do.
- **Security, compliance, legal:** data flows, permissions, retention,
  controls, audit trail.
- **Engineers:** architecture, interfaces, runbook.

**Check yourself.** The VP asks "how accurate is it?" What do you avoid
saying, and what do you say instead?

**Answer:** Avoid a vague or unmeasured "about 90%". Say: "On 200 real
questions from your team, 94% were correct and fully supported by your
documents, and there were zero critical errors on the 30 high-risk cases.
Here are the failure types and our fixes."

---

## 7. Field feedback and reusable assets

- **Log patterns across customers:** the same parsing problem, the same
  missing connector, the same eval need.
- **Report product feedback with evidence:** "3 of 5 customers needed SSO-aware
  retrieval filters. It cost us two weeks each. Proposal: …"
- **Codify working patterns:** templates, internal libraries, MCP servers for
  common systems, evaluation harnesses, deployment scripts and playbooks.
  This is what makes an FDE team scale.

**Check yourself.** You've built a custom Salesforce integration for three
customers. What should you do next?

**Answer:** Turn it into a reusable, documented component (for example an MCP
server or an internal library) and give the product team the evidence, so
future deployments take days instead of weeks.

---

## 8. The LLM system design interview: a 10-step framework

Use this checklist out loud in any design round:

1. **Clarify requirements:** users, use cases, scale (requests per day),
   latency needs, languages, constraints (privacy, budget, on-prem).
2. **Define success metrics:** business, quality and guardrail metrics.
3. **Sketch the high-level architecture:** client → API/backend →
   orchestration → model(s) → retrieval and tools → data stores.
4. **Data and ingestion:** sources, parsing, chunking, metadata, permissions,
   freshness and re-indexing.
5. **Model choice:** capability vs cost vs latency vs privacy; routing
   between models; hosted vs self-hosted.
6. **Retrieval and tools:** hybrid search, reranking, tool design, MCP
   servers; workflow vs agent.
7. **Evaluation:** offline eval set, graders, retrieval vs answer metrics,
   CI regression tests.
8. **Safety and security:** injection defences, permissions, PII, human
   approval, moderation.
9. **Scale, latency and cost:** caching, streaming, batching, rate limits,
   cost per request at scale.
10. **Monitoring and iteration:** tracing, dashboards, feedback loops,
    rollout strategy (canary, A/B).

**Tips:** state your assumptions, draw boxes, talk trade-offs ("I'd choose X
over Y because…"), and keep coming back to metrics and evals. Interviewers
reward **structured thinking and trade-off awareness** more than naming
products.

---

## 9. Worked design: "Design an AI support assistant for an e-commerce company"

**1. Requirements:** 50,000 tickets/day by email and chat, in English and
Spanish. Agents currently answer manually. Goal: faster responses. Data: a help
centre (2,000 articles), order database, refund policy. Constraint: no PII
leaks; refunds over $100 need human approval.

**2. Metrics:** business is average handle time −30% and CSAT flat or up.
Quality is ≥ 95% correct and faithful drafts and ≥ 80% agent acceptance.
Guardrails are zero PII leaks, p95 latency < 4 s for chat, and < $0.03 per
ticket.

**3. Architecture:**

```
Chat/Email → API gateway (auth, rate limit) → Orchestrator (workflow)
   ├─ Router: classify intent (small model) → order status | refund | how-to | other
   ├─ Tools: order_lookup(order_id, user) [read-only], create_refund_request [needs approval]
   ├─ Retrieval: hybrid search + rerank over help centre (per-language, versioned)
   ├─ Generator: frontier model, grounded prompt, citations, structured output
   └─ Checks: PII filter, citation validation, policy rules → agent UI (draft) or auto-send (low risk)
Observability: tracing, cost/latency dashboards, feedback buttons → eval set
```

**4. Data:** help centre articles chunked by section with language and
version metadata, re-indexed on update. Orders accessed through tools (not
embedded), scoped to the authenticated customer.

**5. Models:** a small model for routing and simple FAQs, a frontier model for
complex replies, prompt caching for the system prompt and tools, batch APIs
for nightly analytics.

**6. Workflow vs agent:** mostly a **workflow** (routing + retrieval + tools),
with a constrained agent loop only for multi-step investigations, under step
and budget limits.

**7. Evals:** 500 historical tickets with gold answers and labels, deterministic
checks (order ID present, policy limits), a calibrated faithfulness judge,
retrieval recall@5, all in CI.

**8. Safety:** ticket text treated as untrusted, refunds over $100 need agent
approval, PII redaction in logs, pseudonymous IDs to providers, no external
links in replies.

**9. Scale and cost:** 50k × ~4k tokens; caching and routing bring cost under
target; streaming for chat; rate-limit handling with backoff.

**10. Rollout:** drafts only for one category → measure acceptance → expand →
auto-send for the lowest-risk categories once metrics hold, with a canary and
rollback.

---

## 10. Product sense and UX for AI features

- **Set expectations:** show what the AI can and can't do. Label AI-generated
  content.
- **Show sources:** citations and links build trust and let users verify.
- **Keep humans in control:** editable drafts, approve/reject, undo.
- **Design for failure:** graceful "I don't know", easy escalation to a human,
  clear error messages.
- **Latency UX:** stream text, show progress for agent steps ("searching
  orders…"), and use optimistic UI.
- **Collect feedback in context:** thumbs up/down with an optional reason, and
  track edits to drafts. Edits are gold for evals.
- **Match automation to risk:** suggest → draft → auto-act as confidence and
  evidence grow.

**Check yourself.** Users don't trust the AI drafts and rewrite them from
scratch. Name two UX changes that could help.

**Answer:** Show the sources behind each draft (citations), and let users edit
inline with quick feedback. Then use their edits to improve the system and
report improvements back to them.

---

## 11. Customer scenario rounds: how to handle them

FDE loops often include an **ambiguous customer scenario** (reported in
candidate write-ups as heavily weighted). The structure that works:
1. **Don't jump to solutions.** Ask 4–6 discovery questions first.
2. **Restate the problem** and the success metric in one sentence.
3. **Diagnose with evidence:** "First I'd look at traces of failing cases…"
4. **Propose a phased plan** with quick wins first.
5. **Name the trade-offs and risks**, and how you'd measure progress.
6. **Communicate:** what you'd tell the customer and when.

**Example: "The customer's RAG bot hallucinates. What do you do in the first
48 hours?"**
- **Hours 0–4:** ask which questions, how often, how they're noticing it, and
  what the impact is. Get trace access and 20–50 failing examples.
- **Hours 4–24:** classify the failures: retrieval misses (missing or stale
  documents, chunking, filters) vs generation (ignoring context, no "I don't
  know" path). Check ingestion quality on the worst documents.
- **Hours 24–48:** ship quick wins, such as a grounded prompt with "say you
  don't know" and citation validation, removing stale document versions, and
  adding a reranker if recall is fine but precision is poor. Stand up an eval
  set from the failing cases with baseline numbers. Send the customer a short
  written update: findings, fixes shipped, the next week's plan, and the
  metrics to watch.

**Take-home builds** (often 3–5 hours, for example "build an agent over these
documents"): prioritise a working end-to-end slice, a small eval set with
results, clear README trade-offs and "what I'd do next". Evals and judgment
impress more than extra features.

---

## 12. Drill: discovery, then a 60-second readout

Use the logistics COO role-play twice (chat: *"FDE scenario: logistics COO,
then ask me for a readout"*).
1. **Discovery (5–10 minutes):** ask your questions; the tutor answers in
   character.
2. **Readout (60 seconds, out loud):**
   - **The problem we agreed on** (in their words, with a number).
   - **A narrow pilot** (one team, one workflow, 4–6 weeks).
   - **The success measure** (baseline → target).
   - **The decision I need from you** (data access, a pilot team, an owner).

The readout tests whether you actually *heard* the answers. If you can't
fill in a number or a decision, your discovery wasn't finished.

---

## Boss fight

**Role-play prompt (use the chat's "FDE scenario" mode):** "I'm the COO of a
200-person logistics company. Our dispatchers spend hours answering driver
questions about routes, policies and paperwork. Someone told me AI can fix
this. Can you help?"

**What a great answer covers:** discovery questions (volume, question types,
channels, where policies live, languages, what errors cost, safety-critical
topics); a measurable goal (for example answer 60% of driver questions
instantly with ≥ 95% correctness, and cut dispatcher time on questions by
half); a narrow pilot (policy and paperwork questions over SMS or chat,
dispatcher escalation, no route changes by the AI); the architecture (RAG over
policies + tools for shipment lookup, with permissions); evals from real
historical questions; safety (no safety-critical driving instructions, escalate
to humans); a rollout and reporting plan.

---

## Interview practice (answer out loud)

**Q1. What does a forward deployed engineer do, and why are you a fit?**

**Model answer (adapt the last part to you):** "An FDE embeds with customers
to take AI from a promising demo to a production system that moves a business
metric. That covers discovery and scoping, building the integration, RAG,
agents and tools on their real data, proving quality with evals, and handing
over something maintainable, while feeding patterns back into the product. I
like that mix of engineering depth and customer impact. I've [example of
shipping something end to end, working with stakeholders, learning a domain
fast]."

**Q2. A customer says, 'We want AI.' What do you do in the first meeting?**

**Model answer:** "Ask before proposing. What's the pain today, who has it, how
often, and what does it cost? I'd ask them to walk me through the current
process and show real examples. I'd find where the data lives and what
constraints apply. I'd ask what success would look like as a number, and what
must never go wrong. Then I'd propose a narrow, measurable first slice with a
human in the loop, plus the evidence we'd gather to decide whether to
expand."

**Q3. Design an LLM-powered system for [X]. (Use the framework.)**

**Model answer outline:** "Let me clarify requirements first: users, scale,
latency, languages, constraints. Success would be [business, quality and
guardrail metrics]. At a high level: [architecture]. For data: [ingestion,
chunking, permissions, freshness]. Models: [choice and routing]. It's mostly
a workflow because [reason], with tools for [actions]. Evals: [eval set,
graders, retrieval vs answer metrics]. Safety: [injection, permissions, PII,
approvals]. Cost and latency: [caching, streaming, routing, the numbers].
Finally, monitoring and rollout: [tracing, feedback, canary]."

**Q4. How do you decide scope for a 6-week engagement?**

**Model answer:** "Start from the business metric and pick the slice with the
best value-to-risk ratio: high volume, low risk, data available, a clear
measure of success. I'd make trade-offs explicit with the customer, including
what's in, what's out, and what each addition costs in time. Plan
checkpoints: a feasibility spike in week 1, an eval baseline in week 2, a
pilot by week 4, and a production hardening plan by week 6."

**Q5. Tell me about a time you had to push back on a customer or stakeholder.
(Behavioral: use STAR.)**

**How to answer:** Situation, Task, Action, Result. A strong FDE version: the
customer wanted full automation of a risky process; you proposed a
human-in-the-loop pilot with metrics; you showed evidence (eval results,
failure cases); the result was a safer launch, measured improvement, and
trust that led to expansion. Prepare 4–5 STAR stories: conflict, failure,
ambiguity, a fast learning curve, and delivering under a deadline.

**Q6. The pilot met its quality targets, but users aren't adopting it. What do
you do?**

**Model answer:** "Talk to the users and watch them work. Usually it's
workflow fit, trust or friction: the tool lives in a separate tab, drafts take
too long to fix, or there are no sources to verify. I'd look at usage data and
edit patterns, embed it into their existing tools, show citations, make
editing and feedback easy, and get champions on the team. Adoption is a
product problem as much as a model problem."
