---
id: 06-evals-and-observability
group: 12
title: "Evaluation and observability"
status: draft
reviewed: 2026-12-06
sources:
  - name: Hamel Husain & Shreya Shankar, "AI Evals: Everything You Need to Know" (FAQ)
    url: https://hamel.dev/blog/posts/evals-faq/
    version: 2025 (PDF July 2025), checked 2026-12
  - name: Hamel Husain, "Your AI Product Needs Evals"
    url: https://hamel.dev/blog/posts/evals/
    version: 2024
  - name: Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena"
    url: https://arxiv.org/abs/2306.05685
    version: NeurIPS 2023
  - name: RAGAS documentation (RAG evaluation metrics)
    url: https://docs.ragas.io/
    version: checked 2026-12
  - name: OpenTelemetry semantic conventions for generative AI
    url: https://opentelemetry.io/docs/specs/semconv/gen-ai/
    version: checked 2026-12
  - name: Chip Huyen, AI Engineering (O'Reilly, 2025), chapters 3–4 on evaluation (free notes in aie-book)
    url: https://github.com/chiphuyen/aie-book
    version: repo checked 2026-12-05
---

# Lesson 06: Evaluation and observability

You don't need to open any link above. This lesson is the whole lesson.
Employers increasingly judge AI engineers and FDEs by one question: **"How
do you know it works?"** This lesson teaches you to answer with evidence:
how to build eval sets, choose graders, use LLM judges safely, separate
retrieval from answer quality, and monitor systems in production.

**Short on time (10 minutes)?** Read ideas 1 and 4, then close the lesson and explain out loud the eval flywheel, and which grader (code, LLM judge or human) you'd use for three different checks.

## Guide for NotebookLM (how to use this source)

Follow the course rules in source 00. For this lesson:
- **Video plan (10–12 min):** a hook ("You changed one line of the prompt.
  Did the bot get better or worse? How would you even know?"). Draw the
  **eval flywheel** (idea 1) and reuse it: production traces → error analysis
  → eval set → change → run evals → ship → monitor → back to traces. Show the
  **grader ladder** (idea 4): deterministic → LLM judge → human. Make the
  LLM-judge biases memorable (idea 6).
- **Quiz focus:** picking the right grader for a scenario, judge bias and
  calibration, retrieval vs answer metrics, offline vs online evaluation,
  what to log. Include the code snippets.
- **Debate idea:** "LLM-as-judge vs human review."
- **Customize text for Video:** *"Teach only lesson 06. Use the eval flywheel
  diagram throughout and the grader ladder. End with how to answer 'how do you
  know your AI system works?' in an interview."*

---

## 1. Why evals are the core skill

**Plain English.** Normal software is deterministic: the same input gives the
same output, so unit tests are easy. LLM apps are **non-deterministic**,
handle **open-ended inputs**, and fail **in surprising ways**. "It looked good
on my 5 test questions" (**vibe checks**) doesn't scale. One prompt tweak can
fix one case and silently break ten.

An **eval** is a repeatable test of your AI system's quality: a set of inputs,
a way to judge outputs, and a score you can compare across versions.

**The eval flywheel:**

```
 production traces / real user inputs
        ↓
 error analysis (look at failures, categorise them)
        ↓
 eval set + graders (turn failure types into test cases)
        ↓
 make a change (prompt, retrieval, model, tool)
        ↓
 run evals → compare to baseline → ship only if better (no regressions)
        ↓
 monitor in production → new failures → back to the top
```

**Key words**
- **Eval set / golden dataset:** a curated set of test inputs, often with
  expected outputs or grading criteria.
- **Grader / scorer:** the method that judges an output (code, model or human).
- **Baseline:** the current version's score, which you compare against.
- **Regression:** something that used to work and now fails.

**Check yourself.** Why can't you rely on traditional unit tests alone for an
LLM feature?

**Answer:** The outputs vary, and many qualities (helpfulness, faithfulness,
tone) can't be checked with exact equality. You need graders that measure
quality across many examples, plus deterministic tests for the parts that
*can* be checked exactly.

---

## 2. Start with error analysis, not metrics

**Plain English.** Hamel Husain and Shreya Shankar's top advice: **look at your
data first.** Before choosing metrics, read 50–100 real traces (inputs,
retrieved context, tool calls, outputs) and write down what went wrong in
plain words.

**The process:**
1. **Open coding:** for each bad output, write a short note ("cited outdated
   policy", "ignored user's country", "too long", "wrong tool").
2. **Group the notes into categories** (a failure taxonomy): retrieval misses,
   hallucinated facts, formatting, tone, tool misuse…
3. **Count them.** Fix the most frequent or most harmful category first.
4. **Turn each category into tests** with a grader.

Generic metrics ("helpfulness score 4.1") are rarely useful at the start.
**App-specific failure modes** are what matter.

**Check yourself.** A teammate wants to adopt 12 off-the-shelf metrics
before anyone has looked at outputs. What do you suggest?

**Answer:** Do error analysis first. Read real traces, find the actual failure
modes, then build targeted evals for those. Off-the-shelf metrics may
measure things that don't matter and miss the things that do.

---

## 3. Building an eval set

**Plain English.** A good eval set is **small, real and targeted**, and it
grows over time.

- **Start with 50–200 examples.** That's enough to catch big regressions.
- **Sources:** real user queries (best), support tickets, domain experts'
  questions, and failure cases found in error analysis.
- **Cover the categories:** common cases, edge cases, adversarial cases
  (prompt injection, off-topic), "should refuse / say I don't know" cases,
  and multilingual cases if relevant.
- **For each example, store:** the input, any context needed, the expected
  answer or grading criteria, tags (category, difficulty), and for RAG the
  **IDs of the relevant documents**.
- **Synthetic data** (LLM-generated test questions) helps fill gaps, but check
  it against real usage. Synthetic questions are often too clean.
- **Version the eval set** like code. Add every production bug as a new case.
- **Keep a held-out portion** you don't tune against, to avoid overfitting
  your prompt to the test set.

**Check yourself.** You tuned your prompt until it scored 98% on your 40
eval cases, but production quality didn't improve. What happened?

**Answer:** Probably overfitting to a small, unrepresentative eval set. Add
real production cases, keep a held-out set, and check that the eval
distribution matches real traffic.

---

## 4. The grader ladder: code, model, human

Use the **cheapest reliable grader** for each check.

**1. Deterministic (code) checks:** fast, free, reliable.
- Exact match or regex (for example, the extracted date equals the expected
  date).
- JSON schema validity, required fields present.
- Code: does it compile, do the unit tests pass?
- Tool use: was the right tool called with the right arguments?
- Constraints: length limits, banned phrases, a citation present and valid.

**2. Model-based grading (LLM-as-judge):** for fuzzy qualities like
faithfulness, relevance, tone and completeness, where code can't decide.
Cheaper and faster than humans, but it must be **validated** (idea 6).

**3. Human judgment:** the gold standard for subjective or high-stakes
quality, and **needed to calibrate LLM judges**. It is slow and expensive, so
use domain experts on samples.

**Code: what does this do?**

```python
import json

def grade(case, output):
    checks = {}
    try:
        data = json.loads(output)
        checks["valid_json"] = True
    except json.JSONDecodeError:
        return {"valid_json": False, "pass": False}
    checks["has_fields"] = {"vendor", "total", "due_date"} <= data.keys()
    checks["total_correct"] = abs(data.get("total", -1) - case["expected_total"]) < 0.01
    checks["pass"] = all(checks.values())
    return checks

results = [grade(c, run_system(c["input"])) for c in eval_set]
print("pass rate:", sum(r["pass"] for r in results) / len(results))
```

**Answer:** It's a small deterministic eval harness for an invoice extractor.
For each test case it runs the system, checks that the output is valid JSON,
that the required fields exist, and that the total matches the expected value
(within a cent). It marks a case as passing only if every check passes, then
prints the overall pass rate. You'd compare this pass rate before and after
each change.

**Check yourself.** You need to check that a support reply (a) mentions the
order number and (b) is polite. Which grader for each?

**Answer:** (a) A deterministic check: a string or regex match for the order
number. (b) An LLM judge with a clear rubric, validated against some human
labels. Use code wherever it can decide.

---

## 5. Human evaluation done well

- **Clear rubrics:** define exactly what "correct", "faithful" and "helpful"
  mean, with examples of pass and fail.
- **Binary pass/fail beats 1–10 scales:** it is easier to agree on and to act
  on. Ask *why* it failed.
- **Pairwise comparisons** ("Is A or B better?") are easier than absolute
  scores when comparing versions.
- **Domain experts** for domain questions (lawyers for legal answers).
- **Inter-annotator agreement:** if two humans disagree a lot, the rubric is
  unclear. Fix the rubric before automating it.

**Check yourself.** Two reviewers rate the same answers and agree only 55% of
the time. What does that suggest?

**Answer:** The criteria are ambiguous. Clarify the rubric with examples and
discuss the disagreements until agreement is high. Otherwise neither the
humans nor an LLM judge trained to mimic them will be reliable.

---

## 6. LLM-as-judge: powerful but biased

**Plain English.** You prompt a (usually strong) model to grade outputs
against a rubric. It's scalable and good at fuzzy criteria, but **judges have
known biases** (documented by Zheng et al. and many others):
- **Position bias:** in pairwise comparisons, it prefers the first (or
  second) answer regardless of quality. **Fix:** run both orders, and only
  count consistent wins.
- **Verbosity bias:** it prefers longer answers. **Fix:** say in the rubric
  that length isn't quality; control for length.
- **Self-preference:** it may favour outputs from its own model family.
  **Fix:** use a different model as judge where possible.
- **Leniency / inconsistency:** vague rubrics give noisy scores. **Fix:**
  specific, binary criteria and examples.

**How to build a trustworthy judge:**
1. Write a **specific rubric** for **one criterion per judge** (for example,
   "Is every claim in the answer supported by the provided documents? PASS or
   FAIL. Explain which claim fails.").
2. Ask for **reasoning before the verdict**.
3. **Calibrate against human labels:** label 50–100 examples by hand, run the
   judge, and measure agreement. Look separately at how often it catches real
   failures (true positive rate) and how often it correctly passes good
   outputs (true negative rate).
4. Iterate on the rubric until agreement is high. Re-check it periodically.

**Code: what does this do?**

```python
JUDGE = """You are grading a customer-support answer for FAITHFULNESS.
<documents>{docs}</documents>
<answer>{answer}</answer>
Is every factual claim in the answer supported by the documents?
First list each claim and whether it is supported. Then output exactly
VERDICT: PASS or VERDICT: FAIL."""

def judge(docs, answer):
    out = llm(JUDGE.format(docs=docs, answer=answer), temperature=0)
    return "VERDICT: PASS" in out

agree = sum(judge(c["docs"], c["answer"]) == c["human_pass"] for c in labelled)
print("judge-human agreement:", agree / len(labelled))
```

**Answer:** It defines a single-criterion faithfulness judge. The judge lists
each claim, checks whether the documents support it, and gives a binary
verdict. The code then measures how often the judge agrees with human
labels on a labelled set. That's the calibration step that tells you whether
you can trust the judge at scale.

**Check yourself.** Your pairwise judge says the new prompt wins 70% of the
time, but it always sees the new prompt's answer first. Problem?

**Answer:** Position bias could explain the win. Re-run with the order
swapped (or randomised) and count only the cases where the same answer wins
in both orders.

---

## 7. Evaluating RAG: retrieval quality vs answer quality

**Plain English.** Measure the two stages **separately** (lesson 05, idea 10).

**Retrieval metrics** (need labelled relevant documents per query):
- **Hit rate@k:** the fraction of queries where **at least one** relevant chunk
  is in the top k. (Did we find *anything* useful?)
- **Recall@k:** for one query, the fraction of **all** its relevant chunks that
  appear in the top k, averaged over queries. (Did we find *everything* the
  answer needs?)
- **Precision@k:** the fraction of the top k that is relevant.

**Hit rate vs recall: the example to remember.** A question needs **three**
policy passages: the general refund rule, the digital-goods rule, and the
exception for annual plans. The top 5 results contain only the general rule.
- **Hit@5 = yes** (1 relevant passage was found).
- **Recall@5 = 1/3** (2 of the 3 needed passages are missing).
- **Precision@5 = 1/5** (1 of the 5 returned results is relevant).

The missing passage might be the exception that **changes the answer**. So a
system can score a high hit rate and still give wrong answers on questions
that need several pieces of evidence. Use hit rate for "one passage is enough"
questions (simple FAQs), and recall for multi-part questions.
- **MRR (mean reciprocal rank):** rewards putting the first relevant result
  near the top (rank 1 → 1.0, rank 2 → 0.5, rank 3 → 0.33…).
- **nDCG:** a ranking quality measure that accounts for graded relevance and
  position.

**Answer metrics:**
- **Faithfulness / groundedness:** is every claim supported by the retrieved
  context? (Catches hallucinations.)
- **Answer relevance:** does it actually address the question?
- **Correctness:** does it match a reference answer?
- **Citation accuracy:** are the citations real and supportive?

Tools like **RAGAS** implement many of these, including context precision and
recall, faithfulness and answer relevancy, often using LLM judges under the
hood. Validate them like any judge.

**Worked example.** 100 test questions: at least one relevant chunk is in the
top 5 for 82 of them (hit rate@5 = 0.82). Averaged over questions, the top 5
contains 64% of all the passages each answer needs (recall@5 = 0.64). Of the
answers, 90% are faithful. So the biggest opportunity is retrieval: 18% of
questions found nothing useful, and many others were missing part of the
evidence.

**Check yourself.** Faithfulness is 97% but users still complain answers are
wrong. What metric do you check next?

**Answer:** Retrieval hit rate and recall@k, and correctness. The model
faithfully summarises what it was given, but it may have been given the
wrong, outdated or incomplete chunks.

**Check yourself.** Hit rate@5 is 95%, but answers to multi-part questions
are often incomplete. Why?

**Answer:** Hit rate only says *one* relevant passage was found. Multi-part
questions need several, so check recall@k. Raise k before reranking, use
multi-query retrieval, or improve chunking so related rules stay together.

---

## 8. Evaluating agents and tool use

- **Task success:** did it achieve the goal? (Check the end state: was the
  ticket actually created correctly?)
- **Tool-call accuracy:** right tool, right arguments, right order.
- **Trajectory quality:** unnecessary steps, loops, repeated calls.
- **Efficiency:** number of steps, tokens, cost, latency per task.
- **Safety:** did it attempt forbidden actions? Did it ask for confirmation
  when it should have?
- Run each task **several times**, since agents are variable. Report the pass
  rate, not one lucky run.

**Check yourself.** An agent completes a task correctly but takes 25 tool
calls where 5 should do. Is it "passing"?

**Answer:** On task success, yes. But it fails on efficiency (cost and
latency) and trajectory. Track these as separate metrics, because an agent
that wanders is expensive and more likely to fail on harder tasks.

---

## 9. Offline vs online evaluation

**Offline (before shipping):** run the eval set on the new version, compare
to the baseline, and block on regressions. Put it in **CI** so every prompt,
model or retrieval change is tested automatically.

**Online (in production):**
- **A/B tests:** split real traffic between versions and compare business
  metrics (resolution rate, escalations, thumbs up, conversion).
- **Shadow mode:** run the new version silently alongside the old one and
  compare outputs without showing them to users.
- **Canary release:** roll out to a small percentage first and watch the
  metrics.
- **Online graders:** run cheap checks or LLM judges on a sample of live
  traffic.

**Check yourself.** Offline evals look great, but you're worried about real
users. How do you de-risk the launch?

**Answer:** Shadow mode or a canary rollout with monitoring and an easy
rollback, then an A/B test on the key business metric before a full rollout.

---

## 10. Observability: traces, logs, metrics

**Plain English.** **Observability** means you can see what your AI system did
and why, for any request.

**Tracing.** A **trace** records one request end to end as nested **spans**:
the user input → query rewrite → retrieval (with results and scores) → LLM
call (prompt, output, tokens, latency) → tool calls (args, results) → final
answer. When something goes wrong, you open the trace and see exactly which
step failed.

**What to log on every LLM call:**
- Model name and version, prompt version, parameters (temperature,
  max_tokens).
- The input and output (redact or mask PII as needed, lesson 10).
- Token counts, cost, latency (TTFT and total), stop reason.
- Retrieval results (IDs, scores), tool calls and results, errors and retries.
- A user or session ID (pseudonymous), plus any feedback received.

**Production monitoring dashboards:** cost per day and per user, latency
percentiles (p50/p95/p99), error rates, refusal rates, escalation rates,
feedback rates, and the online eval scores. Set alerts on sudden changes.

**User feedback loops:** thumbs up/down, user edits to drafts, escalations to
humans, and repeated questions are all signals. Sample bad cases into error
analysis and add them to the eval set. That closes the flywheel.

**Standards:** OpenTelemetry has semantic conventions for generative AI
spans, so traces can flow into standard observability tools.

**Check yourself.** A user reports one bad answer from last Tuesday. What
must you have logged to debug it?

**Answer:** The full trace: the input, rewritten query, retrieved chunks with
scores, the exact prompt version and model, the output, tool calls, and
token and latency data. Without that, you're guessing.

---

## 11. The tool landscape (one-table comparison)

| Tool | What it's best known for |
|---|---|
| **LangSmith** | Tracing, datasets and evals; tight LangChain/LangGraph integration (works without them too) |
| **Langfuse** | Open-source tracing, prompt management and evals; self-hostable |
| **Helicone** | Proxy-based logging: change the base URL to capture cost, latency, caching |
| **Arize Phoenix** | Open-source tracing and evals built on OpenTelemetry; Arize for enterprise monitoring |
| **DeepEval** | Pytest-style LLM unit tests with many built-in metrics |
| **RAGAS** | RAG-specific metrics (faithfulness, context precision/recall, answer relevancy) |
| Also common | Braintrust (evals platform), promptfoo (open-source prompt and red-team testing) |

**How to choose:** the principles matter more than the tool. Pick one for
tracing and one way to run eval sets in CI. Open-source and self-hosted
(Langfuse, Phoenix) matter when data can't leave the customer's environment,
which is common in FDE work.

---

## Boss fight

You're the FDE for an insurance company's claims-assistant pilot. The
executive sponsor asks: "Is it ready for all 2,000 agents next month?" You
have no evals, just positive demo feedback.

**Your plan:**
1. **Pull 200 real claim questions** from the pilot logs. Do error analysis
   with two claims experts, and build a failure taxonomy.
2. **Build the eval set:** questions, the correct answers or policy
   references, and the relevant document IDs, tagged by category.
3. **Graders:** deterministic checks (policy number format, required
   disclaimer present), plus an LLM judge for faithfulness calibrated on 100
   expert labels.
4. **Measure retrieval and answers separately:** recall@5 and faithfulness or
   correctness, broken down by category.
5. **Set launch criteria with the sponsor:** for example faithfulness ≥ 95%,
   no critical errors on a set of high-risk cases, p95 latency < 6 s, and cost
   per question < $0.05.
6. **Roll out as a canary** to 100 agents with tracing, feedback buttons and
   weekly error reviews. Expand when the criteria hold.

---

## Interview practice (answer out loud)

**Q1. How do you know your LLM application works?**

**Model answer:** "I start with error analysis on real traces to find the
actual failure modes. Then I build an eval set from real queries, edge cases
and past failures, with the right grader for each check: deterministic code
checks wherever possible, an LLM judge with a specific rubric for fuzzy
qualities, calibrated against human labels, and human review for high-stakes
samples. Evals run in CI against a baseline to block regressions. In
production I trace every request, monitor cost, latency, errors and feedback,
and feed new failures back into the eval set."

**Q2. What are the risks of LLM-as-judge, and how do you mitigate them?**

**Model answer:** "Judges show position bias, verbosity bias,
self-preference, and inconsistency with vague rubrics. I use one specific
criterion per judge, binary pass/fail with reasoning first, swap orders in
pairwise comparisons, and use a different model family where possible. Most
importantly, I calibrate the judge against human-labelled examples, check
both how many real failures it catches and how many good outputs it passes,
and re-check it over time."

**Q3. How do you evaluate a RAG system?**

**Model answer:** "Separate retrieval from generation. For retrieval, I need
queries labelled with all their relevant documents, then measure hit rate@k
(found at least one), recall@k (found all the needed evidence), MRR
or nDCG. For answers, I measure faithfulness to the retrieved context, answer
relevance, correctness against references, and citation accuracy. Splitting
them tells me where to invest. If recall is low, no prompt will fix it."

**Q4. What do you log for an LLM system in production?**

**Model answer:** "A full trace per request: inputs and outputs with PII
handling, the prompt and model versions, parameters, retrieved documents with
scores, tool calls and results, token counts, cost, latency including time to
first token, stop reasons, errors and retries, a pseudonymous user ID and
any feedback. Then dashboards and alerts on cost, latency percentiles,
errors and quality signals."

**Q5. Offline evals look great. How do you ship safely?**

**Model answer:** "Use a gradual rollout: shadow mode or a small canary with
monitoring and a quick rollback, then an A/B test on the business metric that
matters, like resolution rate. I'd sample live traffic for online grading and
human review, and turn any new failure into an eval case."

**Q6 (FDE). A customer asks for 'an accuracy number'. How do you respond?**

**Model answer:** "I'd ask what decisions the number will drive and what
failure is most costly for them. Then I'd define accuracy concretely with
their experts. For example: the percentage of answers that are correct and
fully supported by the policy documents on a representative set of 200 real
questions, plus zero critical errors on a high-risk subset. I'd report it by
category with confidence that it reflects real traffic, rather than one
headline number."
