---
id: 01-ai-engineer-role
group: 1
title: "The AI engineer's role"
status: draft  # becomes "approved" after the learner reviews it
reviewed: 2026-12-05
sources:
  - name: swyx, "The Rise of the AI Engineer" (Latent Space, June 2023)
    url: https://latent.space/p/ai-engineer
    version: original essay; read as history of the term
  - name: Microsoft, Generative AI for Beginners, lessons 01-02
    url: https://github.com/microsoft/generative-ai-for-beginners
    version: main branch, checked 2026-12-05
  - name: Anthropic, "Building effective agents"
    url: https://www.anthropic.com/engineering/building-effective-agents
    version: December 2024
  - name: Chip Huyen, AI Engineering (O'Reilly, 2025), free notes in chiphuyen/aie-book
    url: https://github.com/chiphuyen/aie-book
    version: repo checked 2026-12-05
  - name: The Pragmatic Engineer, "Forward deployed engineers"
    url: https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers
    version: 2025 article
  - name: OpenAI careers, Forward Deployed Engineer posting
    url: https://openai.com/careers/forward-deployed-engineer-(fde)
    version: listing seen 2026-12
---

# The AI engineer's role

You don't need to open any link above. This lesson is the whole lesson.
It has 10 small ideas. Each one has a plain explanation, an example, and a
question. There's also code to read, a boss fight, and interview questions
to answer out loud at the end.

**Short on time (10 minutes)?** Read ideas 1–2, then close the lesson and explain out loud what an AI engineer does in a week, and how that differs from an ML engineer, using the bank-bot example.

## Guide for NotebookLM (how to use this source)

This document is lesson 1 of a 14-part course called **AI Fundamentals**.
It is the complete and trusted lesson for this topic.

**Who the learner is.** A software engineer preparing for **AI engineer** and
**forward deployed engineer (FDE)** interviews. They study on an iPhone in
short sessions. They learn best from plain English, concrete examples and
step-by-step explanations, and they forget material that is only skimmed.

**Your role.** Act as a patient tutor and interview coach for this lesson.
- Teach only what this document says. Do not add outside facts, product
  claims or model names that are not here. If something is not covered, say so.
- Define each key word the first time you use it.
- Explain *why*, not just *what*. Use the lesson's examples, or a similar
  everyday example.
- Keep the order of the 10 ideas. Each idea builds on the one before.

**When making a Video or Audio Overview.**
- Aim for 8–12 minutes. Walk through ideas 1–10 in order, one at a time. Draw the AI engineering stack (idea 8) as a layered diagram.
- For each idea: the plain explanation, then the example, then one common
  mistake or confusion.
- Show the "circles inside circles" picture for AI → ML → deep learning → LLMs,
  and the workflow-versus-agent contrast, as simple diagrams.
- End with how to answer interview question Q1 out loud.

**When making a Quiz or Flashcards.**
- Write one or two questions per idea, plus the interview questions at the end.
- Prefer scenario questions ("A team wants to… what should they do?") over
  definition recall.
- Every answer must explain *why* it is right and why the tempting wrong
  option is wrong.
- Flashcards: a short question on the front; a one-sentence answer plus one
  sentence of "why" on the back.

**When chatting.** If the learner asks for interview practice, ask one
interview question at a time, wait for their answer, then give feedback
against the model answer: what was strong, what was missing, and a better
one-sentence version.

---

## 1. What an AI engineer actually does

**Plain English.** An AI engineer builds useful products *on top of* models
that someone else already trained. They don't usually train the big model.
They pick a model, give it the right instructions and information, connect it
to tools and data, check that its answers are good, and ship it to real users.

**Key words**
- **Model:** a program that learned patterns from lots of data and can now
  make predictions (for an LLM, the prediction is the next piece of text).
- **Foundation model:** a big general model (like Claude, GPT or Gemini) that
  many products are built on.
- **Product:** the thing a user touches: a chat assistant, a search box, a
  support bot.

**Example.** A bank wants a bot that answers questions about its own fee rules.
The AI engineer:
1. picks a model (say Claude),
2. writes the instructions ("answer only from the bank's documents"),
3. connects the bank's fee documents so the model can look things up (this is
   *retrieval*, idea 6),
4. builds a test set of 50 real questions with correct answers and checks the
   bot against it (this is an *eval*),
5. watches cost, speed and mistakes after launch.

None of these steps trains a new model.

**Check yourself.** Which of these is most typical AI engineer work?
- A) Designing a new neural network architecture
- B) Building a support bot on Claude with company documents and an eval set
- C) Labelling 1 million images for training

<details><summary>Answer</summary>

**B.** AI engineers build products on existing models. A is research or ML
engineering. C is data labelling work.
</details>

---

## 2. AI engineer vs ML engineer (vs data scientist)

**Plain English.** The difference is mostly *where the model comes from*.
- **ML engineer:** builds and trains models from data, then serves them.
  Lots of data pipelines, features, training runs and GPUs.
- **AI engineer:** starts from a ready-made model (usually through an API) and
  builds the product around it. Lots of prompts, retrieval, tools, evals and
  normal software engineering.
- **Data scientist:** analyses data to answer business questions; may build
  models, but the output is often insight, not a product.

swyx's 2023 essay, which popularised the title, drew a line at the API: on
one side people who make models, on the other side people who *use* models
to build products. Chip Huyen's book makes the same split. AI engineering
puts less weight on modelling and training, and more on adapting models
(prompting, retrieval, fine-tuning) and on evaluation.

**Example.** A fraud model that scores card transactions from 200 numeric
features is trained in-house: that is ML engineering. A tool that reads a
customer's complaint email and drafts a reply with Claude is AI engineering.

**Check yourself.** A team fine-tunes an existing open model on 2,000 example
support replies, then ships it behind an API. Which side is that closer to?

<details><summary>Answer</summary>

It is in the overlap, but closer to **AI engineering**. They adapted an
existing model instead of building one from scratch. Fine-tuning is a skill
AI engineers borrow from ML (group 13).
</details>

---

## 3. AI, machine learning, deep learning, generative AI, AGI

**Plain English.** Picture circles inside circles:

```
AI  (any machine doing tasks that seem intelligent)
└─ Machine learning  (learns patterns from data instead of hand-written rules)
   └─ Deep learning  (machine learning with many-layered neural networks)
      └─ Generative AI / LLMs  (deep learning models that produce new text,
                                images, audio; LLMs do text)
```

- **AI:** the whole field. A chess program with hand-written rules counts as AI
  but is not machine learning.
- **Machine learning (ML):** the program learns from examples. A spam filter
  learns from thousands of emails marked spam / not spam.
- **Deep learning:** ML using neural networks with many layers. It powers image
  recognition, speech recognition and LLMs.
- **LLM (large language model):** a deep learning model trained on huge amounts
  of text to predict the next token (a word or piece of a word).
- **AGI (artificial general intelligence):** a hypothetical AI that can do
  most intellectual tasks a human can, across domains. There is no agreed
  definition and no agreed test. Today's systems are strong in many tasks but
  are not generally accepted as AGI. In an interview, say that plainly rather
  than picking a side.

**Check yourself.** Is every machine learning system "deep learning"?

<details><summary>Answer</summary>

**No.** Deep learning is one kind of ML. A decision tree or linear regression
is ML without deep neural networks.
</details>

---

## 4. When a model helps, and when it doesn't

**Plain English.** Use an LLM when the input is messy human language (or
images) and an answer that is *usually right* is still valuable, especially
if a person or a check can catch the mistakes. Don't use one when normal code
can do the job exactly, cheaply and reliably.

| Good fit | Poor fit |
|---|---|
| Summarise a long support ticket | Add up an invoice total |
| Classify free-text feedback into themes | Check whether a date is valid |
| Draft a reply a human then reviews | Move money with no human check |
| Search documents by meaning | Exact lookups by ID |

Questions to ask before using a model:
1. Can plain code or a rule do this exactly? Then use code.
2. What does a wrong answer cost? High cost means you need a human or a check.
3. Can we measure "good"? If not, build an eval set first.
4. Is it worth the cost and delay per request?

**Check yourself.** A team wants an LLM to calculate sales tax on every order.
Good idea?

<details><summary>Answer</summary>

**No.** Tax maths must be exact and normal code does it perfectly and almost
free. An LLM could still help elsewhere, such as answering customer questions
*about* tax rules.
</details>

---

## 5. Training vs inference

**Plain English.**
- **Training:** teaching the model. The model sees huge amounts of data and its
  internal numbers (**weights**) are adjusted. It is slow and very expensive,
  and it happens rarely.
- **Inference:** using the trained model. You send an input (a **prompt**) and
  it produces an output. This happens on every request, and AI engineers pay
  for it per token.

For LLMs, training has two stages:
- **Pretraining:** read a huge amount of text and learn to predict the next token.
- **Post-training:** extra training (for example on example conversations and
  human preferences) so the model follows instructions and behaves helpfully
  and safely.

**Example.** Anthropic training Claude is training. Your app sending
"Summarise this email" to Claude and getting a summary back is inference.

**Check yourself.** Your app's bill went up because users are sending longer
documents. Is that training cost or inference cost?

<details><summary>Answer</summary>

**Inference.** You pay per token sent and received on each request. You never
paid for training the model.
</details>

---

## 6. Embeddings and retrieval (preview)

**Plain English.**
- An **embedding** turns text into a list of numbers (a **vector**) so that
  texts with similar *meaning* get similar numbers. "How do I reset my
  password?" and "I forgot my login" end up close together even though they
  share no words.
- **Retrieval** means finding the most relevant pieces of your own documents
  for a question, often by comparing embeddings.
- **RAG (retrieval-augmented generation):** retrieve the relevant passages
  first, then give them to the LLM with the question so it answers from your
  data instead of guessing.

Why it matters: an LLM only knows what was in its training data up to some
date. It does not know your company's documents or today's news. Retrieval
supplies them at inference time, with no retraining. Groups 6 and 7 go deep.

**Check yourself.** A model gives outdated answers about your product's
pricing, which changed last week. Retrain the model, or add retrieval?

<details><summary>Answer</summary>

**Add retrieval** (RAG) over the current pricing page. It is cheaper and
faster, and it updates the moment the document changes. Retraining is slow
and would be stale again at the next price change.
</details>

---

## 7. Agents (preview)

**Plain English.** An **agent** is an LLM that decides its own next steps and
uses **tools** (search, a calculator, an API, a database) in a loop until the
task is done. Anthropic draws a useful line:
- **Workflow:** *your code* decides the steps; the LLM fills in each step.
- **Agent:** *the LLM* decides which steps and tools to use, and in what order.

Anthropic's advice is to start with the simplest thing that works and only
add agent behaviour when the task really needs flexible steps. Agents cost
more, are slower and are harder to test. Group 9 goes deep, including MCP.

**Example.** "Translate this email" uses one LLM call, with no agent. "Find why
customer #123's order is late and draft an apology" might need an agent: look
up the order, check shipping, read the policy, then write.

**Check yourself.** Every support ticket goes through the same 3 fixed steps:
classify, then retrieve docs, then draft a reply. Workflow or agent?

<details><summary>Answer</summary>

**Workflow.** The steps are fixed and decided by code. You don't need an
agent, and the workflow is cheaper and easier to test.
</details>

---

## 8. The AI engineering stack: where the work actually happens

**Plain English.** An AI product is a stack of layers. The model is just one
of them, and AI engineers spend most of their time on the layers *around* it.

```
┌────────────────────────────────────────────────────────────┐
│ 6. PRODUCT & UX      chat UI, drafts to approve, citations, │  ← lesson 11
│                      feedback buttons, human handoff        │
├────────────────────────────────────────────────────────────┤
│ 5. EVALS & OBSERVABILITY  test sets, graders, traces,       │  ← lesson 06
│                           cost/latency dashboards           │
├────────────────────────────────────────────────────────────┤
│ 4. ORCHESTRATION / HARNESS  workflows, agent loops, tools,  │  ← lessons 07, 08
│                             permissions, retries, limits    │
├────────────────────────────────────────────────────────────┤
│ 3. CONTEXT     prompts, retrieval (RAG), memory, tool       │  ← lessons 03, 05
│                results: what the model sees each call       │
├────────────────────────────────────────────────────────────┤
│ 2. MODEL       which model, settings, maybe fine-tuning     │  ← lessons 02, 09, 13
├────────────────────────────────────────────────────────────┤
│ 1. INFRA & DATA  APIs or GPUs, vector DB, data pipelines,   │  ← lessons 04, 09
│                  security, secrets                          │
└────────────────────────────────────────────────────────────┘
       Safety and governance cut across every layer (lesson 10)
```

**A realistic week for an AI engineer:**
- Monday: read 50 failed conversations from production and group the
  failures (error analysis).
- Tuesday: fix the biggest category. For example, retrieval is missing
  updated policy documents, so fix re-indexing.
- Wednesday: add those failures to the eval set and check that the fix doesn't
  break anything else.
- Thursday: cut cost 30% by caching the long system prompt and routing easy
  questions to a smaller model.
- Friday: demo the improvement to the product team with before/after numbers.

Notice: no model training, lots of data, testing, software engineering and
communication.

**Impact on a product.** AI engineers decide **what the product can do**
(which tasks are reliable enough to automate), **what it costs** to run
per user, **how fast** it feels, and **how safe and trustworthy** it is. These
are product decisions as much as technical ones.

**Check yourself.** A chatbot gives wrong answers. Which layers might be
responsible?

**Answer:** Potentially any of them. Missing or stale data (infra/data), the
wrong documents retrieved (context), a weak model or bad settings (model), a
broken tool loop (harness), or no evals catching it (evals). Good AI
engineers diagnose *which layer* before changing anything. The model is
rarely the first suspect.

---

## 9. Your first look at code: calling a model

**Plain English.** Using a hosted LLM is usually just an **API call**: send
messages, get text back. Everything else in this course builds on this.

**Code: what does this do?**

```python
import anthropic

client = anthropic.Anthropic()            # reads the API key from the ANTHROPIC_API_KEY env var

response = client.messages.create(
    model="claude-sonnet-5-5",            # which model
    max_tokens=300,                       # cap on answer length
    system="You are a concise assistant for a bank's support team.",
    messages=[{"role": "user", "content": "Explain what a wire transfer is in 2 sentences."}],
)

print(response.content[0].text)                                   # the answer
print(response.usage.input_tokens, response.usage.output_tokens)  # what we pay for
print(response.stop_reason)                                       # why it stopped
```

**Answer:** It creates a client (with the key read from an environment
variable, never written in code), sends one request with a system
instruction and a user message, then prints the answer, the number of input
and output tokens (which determine cost, lesson 02), and why generation
stopped (`end_turn` = finished normally; `max_tokens` = cut off). It's
**inference**: no training happens.

**Code: spot the problem.**

```python
client = anthropic.Anthropic(api_key="sk-ant-abc123...")   # ❌
```

**Answer:** The API key is hard-coded in the source. Anyone who sees the code
(or the git history) can use the account. Keys belong in environment
variables or a secret manager, and a leaked key must be revoked
immediately.

---

## 10. Common misconceptions (interviewers test these)

| Misconception | Reality |
|---|---|
| "AI engineers train models." | Mostly they build *with* pretrained models: context, tools, evals, deployment. |
| "A bigger model fixes everything." | Most failures come from missing context, bad retrieval, or no evals. Bigger models also cost more and are slower. |
| "The model learns from our users' chats automatically." | Calling an API doesn't change the model. Nothing is learned unless you deliberately fine-tune or store memory. |
| "Temperature 0 means the answer is always correct." | It only makes outputs more consistent. Consistently wrong is still wrong. |
| "The model looked it up." | Unless you gave it a search or retrieval tool, it answered from patterns learned in training, which may be outdated or invented. |
| "Agents are always better than workflows." | Agents add cost, latency and unpredictability. Use them only when the steps can't be fixed in advance. |
| "If it works in the demo, it's ready." | Demos use friendly inputs. Production needs evals on real, messy inputs, plus monitoring. |

**Check yourself.** A manager says "let's use the model so it learns our
customers over time." What do you clarify?

**Answer:** Calling a model doesn't train it. To use customer history, you'd
**store** relevant information and **retrieve** it per request (memory and
retrieval, lessons 05 and 07), with privacy controls. Fine-tuning is a
separate, deliberate step, and rarely the right tool for facts.

---

## Bonus: what is a forward deployed engineer (FDE)?

An FDE is a software engineer who works *embedded with a customer* to get an
AI system working in that customer's real environment, with their data, their
rules and their users. Palantir created the role. OpenAI, Anthropic and many AI
startups now hire for it. The work is AI engineering plus customer skills:
turning a vague request ("make our support better") into a measurable goal,
building a prototype fast, proving it works with evals, and getting it to
production. Group 14 covers these skills.

---

## Boss fight

A retail company's CEO read about AI and asks you for "an AI that does
everything": answers customer questions, predicts next month's sales, writes
marketing emails, and approves refunds automatically. You have one quarter.

**Your plan:**
- **Sort by fit (idea 4):**
  - *Customer questions:* good LLM fit (messy language, verifiable with
    retrieval over policies). Start here.
  - *Sales prediction:* tabular numbers with lots of history. Classic ML or
    forecasting, not an LLM (lesson 12).
  - *Marketing emails:* good LLM fit, with a human reviewing before sending.
  - *Automatic refund approval:* moves money, so it needs rules in code plus
    human approval above a threshold. The LLM can *draft* the
    recommendation.
- **Workflow or agent (idea 7):** customer questions = a workflow (classify →
  retrieve → draft). No agent needed at first.
- **Retrieval (idea 6):** policies and product data change, so use RAG, not
  training.
- **Cost (idea 5):** inference is paid per token, so estimate the volume × tokens
  per question before promising a budget.
- **Prove it:** build an eval set from 100 real customer questions before
  launch, and report accuracy, cost and latency to the CEO.

---

## Interview practice (answer out loud, about 1-2 minutes each)

**Q1. What does an AI engineer do, and how is it different from an ML engineer?**

<details><summary>Model answer</summary>

"An AI engineer builds products on top of existing foundation models. That
means choosing the model, prompting it, connecting it to data with retrieval
and to tools, evaluating quality, and running it in production within cost
and latency limits. An ML engineer is closer to the model itself: collecting
training data, training and tuning models, and serving them. The rough line
is whether you're building the model or building with it. The roles overlap
in places like fine-tuning and evaluation."
</details>

**Q2. When would you NOT use an LLM?**

<details><summary>Model answer</summary>

"When plain code can do it exactly, like calculations, validation or exact
lookups. When a wrong answer is very costly and there's no human or automatic
check. And when the cost or delay per request isn't worth it. I'd also hold
off if we can't define what a good output is, because then we can't evaluate
it. In that case I'd build a small labelled eval set first."
</details>

**Q3. Training vs inference: which one does an AI engineer usually pay for, and why does that matter?**

<details><summary>Model answer</summary>

"Inference. Training updates the model's weights and is done by the model
provider. Inference is every request we send, billed per input and output
token. That's why prompt length, retrieved context size, caching and model
choice drive our costs and latency."
</details>

**Q4. Workflow or agent? How do you decide?**

<details><summary>Model answer</summary>

"If the steps are known in advance, I use a workflow: code controls the
sequence and the LLM handles each step. It's cheaper, faster and easier to
test. I'd use an agent only when the path really depends on what it finds
along the way and can't be fixed ahead of time. Even then I'd add limits:
fewer tools, a stop condition, and evals on the full task."
</details>

**Q5 (FDE scenario). A customer says "we want AI in our support team." What do you do in your first meeting?**

<details><summary>Model answer</summary>

"I'd ask discovery questions before proposing anything. What's the actual
pain: response time, cost, quality? What does a ticket look like, and how
many are there? Where do the answers live today? What would success look
like in numbers, for example a 30% faster first reply? What can't go wrong,
like refunds or legal statements? Then I'd suggest a small first step, for
example drafting replies for agents to approve on one ticket category, with
an eval set built from their past tickets."
</details>
