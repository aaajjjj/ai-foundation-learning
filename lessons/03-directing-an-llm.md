---
id: 03-directing-an-llm
group: 4
title: "Directing an LLM: prompts, structured output, tool calling"
status: draft
reviewed: 2026-12-06
sources:
  - name: Anthropic, Prompt engineering overview and Interactive Prompt Engineering Tutorial
    url: https://github.com/anthropics/prompt-eng-interactive-tutorial
    version: repo checked 2026-12-05
  - name: Anthropic docs, Tool use (function calling)
    url: https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/overview
    version: checked 2026-12
  - name: Anthropic docs, Prompt caching
    url: https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching
    version: checked 2026-12
  - name: OpenAI docs, Function calling and Structured Outputs (Responses API)
    url: https://platform.openai.com/docs/guides/function-calling
    version: checked 2026-12
  - name: Wei et al., "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models"
    url: https://arxiv.org/abs/2201.11903
    version: NeurIPS 2022
  - name: Yao et al., "ReAct: Synergizing Reasoning and Acting in Language Models"
    url: https://arxiv.org/abs/2210.03629
    version: ICLR 2023
  - name: Microsoft, Generative AI for Beginners, lessons 04, 05, 11
    url: https://github.com/microsoft/generative-ai-for-beginners
    version: main branch, checked 2026-12-05
---

# Lesson 03: Directing an LLM

You don't need to open any link above. This lesson is the whole lesson.
It teaches you how to get an LLM to do the right thing **reliably**: how
requests are structured, how to write instructions, how to use examples
and reasoning, how to get machine-readable output, and how **tool calling**
really works. Interviewers ask about it constantly, especially "who
actually executes the function?"

**Short on time (10 minutes)?** Read idea 7, then close the lesson and explain out loud the six-step tool-calling sequence, and who executes the function at each step.

## Guide for NotebookLM (how to use this source)

Follow the course rules in source 00. For this lesson:
- **Video plan (10–12 min):** a hook ("The model asked to call
  `get_weather`. Did the model call the weather API?"). Then ideas 1–9 in
  order. Draw the **tool-calling sequence diagram** in idea 7 (User → App →
  Model → App runs tool → Model → User) as the centrepiece. Show the
  prompt "before vs after" makeover in idea 2.
- **Quiz focus:** fixing bad prompts, choosing zero-shot vs few-shot, when
  structured output is needed, and the tool-calling sequence (who does what,
  in which order). Include the code snippets.
- **Debate idea:** "Few-shot examples vs detailed instructions."
- **Customize text for Video:** *"Teach only lesson 03. Make the tool-calling
  sequence diagram the centrepiece and stress that the application, not the
  model, executes functions. End with an interview recap."*

---

## 1. How a request to an LLM is structured

**Plain English.** Modern chat APIs take a list of **messages**, each with a
**role**:
- **System:** instructions from *you, the developer*: who the assistant is,
  rules, tone, format. The user usually never sees it.
- **User:** what the person (or your program) is asking.
- **Assistant:** the model's previous replies. You send these back so the
  model "remembers" the conversation. **The API itself is stateless**: it
  remembers nothing between calls unless you resend it.
- **Tool results:** outputs of functions your code ran (idea 7).

**Example (Anthropic Messages API shape):**

```python
client.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=400,
    system="You are a concise support assistant for Acme Bank. "
           "Only answer questions about Acme accounts.",
    messages=[
        {"role": "user", "content": "What's the fee for a wire transfer?"},
        {"role": "assistant", "content": "Domestic wires cost $25."},
        {"role": "user", "content": "And international?"},
    ],
)
```

Other providers use the same ideas with different field names. For example,
OpenAI's Responses API takes `instructions` plus `input`. Under the hood, all
of it becomes one long token sequence with special tokens marking each role
(lesson 02).

**Key words**
- **System prompt:** developer instructions that set behaviour for the whole
  conversation.
- **Stateless API:** each call is independent; conversation memory exists
  only because you resend history.
- **Multi-turn:** a conversation with several back-and-forth messages.

**Check yourself.** A user says "the bot forgot what I said two messages
ago". Most likely cause?

**Answer:** The app didn't resend the earlier messages, perhaps because
history was trimmed to save tokens. The model has no memory between calls
except what's in the request.

---

**What actually crosses the network.** An SDK call is just an HTTP request.
Here's the raw version (lesson 09 covers errors, retries and cost):

```
POST https://api.anthropic.com/v1/messages          ← endpoint (which API)
x-api-key: $ANTHROPIC_API_KEY                        ← authentication (from env var, never in code)
anthropic-version: 2023-06-01                        ← API version header
content-type: application/json

{
  "model": "claude-sonnet-5-5",                      ← which model
  "max_tokens": 200,                                 ← output cap
  "system": "You are a support assistant.",          ← system instructions
  "messages": [{"role": "user", "content": "Where is order 123?"}]   ← conversation
}
```

The response comes back as JSON: the generated `content`, a `stop_reason`
(why it stopped) and `usage` (input and output tokens, which you pay for).
Every later example in this course, including tool calls, is this same
request with more fields.

---

## 2. Writing clear instructions (the core of prompt engineering)

**Plain English.** Treat the model like a brilliant new colleague with **zero
context** about your company. Vague instructions get vague results.

**The checklist:**
1. **Say the task clearly.** What, for whom, and why.
2. **Give context.** Who the audience is, and what the output will be used
   for.
3. **Be specific about format.** Length, structure, tone, language.
4. **State constraints and what to do when unsure.** "If the answer isn't in
   the provided documents, say you don't know." This is one of the simplest
   ways to cut hallucinations.
5. **Separate instructions from data** with clear delimiters, for example XML
   tags like `<document>…</document>`. This prevents confusion, and partly
   helps against injected instructions hidden in data (lesson 10).
6. **Put long documents first, and the question last**, for long-context
   prompts.
7. **Tell it what to do, not only what not to do.** "Write in plain prose
   paragraphs" works better than "Don't use bullet points".

**Before vs after:**

> ❌ "Summarise this."

> ✅ "You are helping a busy account manager prepare for a client call.
> Summarise the support ticket in `<ticket>` tags in 3 bullet points:
> (1) the customer's problem, (2) what has been tried, (3) what they want
> next. Use plain language. If any of these is unknown, write 'unknown'.
> `<ticket>…</ticket>`"

**Roles and behaviour constraints.** A system prompt can give a **role**
("You are a careful financial-compliance reviewer"). This shifts tone,
vocabulary and focus. Constraints define boundaries: topics to refuse,
actions that need confirmation, and style rules.

**Check yourself.** Your bot invents policy details when it can't find them.
What's the simplest prompt-level fix?

**Answer:** Explicitly allow and require uncertainty: "Answer only from the
provided policy. If it isn't covered, say so and offer to connect a human."
Pair it with retrieval of the right documents (lesson 05) and an eval
(lesson 06).

---

## 3. Zero-shot and few-shot prompting

**Plain English.**
- **Zero-shot:** you describe the task with no examples. Works for common
  tasks.
- **Few-shot:** you include a few **input → output examples**. The model
  copies the pattern: format, style, edge-case handling. Very powerful for
  consistent output and for unusual formats.

**Example (few-shot classification):**

```
Classify each support message as BILLING, BUG, or OTHER.

<example>Message: "I was charged twice this month" → BILLING</example>
<example>Message: "The app crashes when I upload a photo" → BUG</example>
<example>Message: "Do you have a student discount?" → BILLING</example>

Message: "The export button does nothing" →
```

**Tips and pitfalls:**
- Use **3–5 varied examples** that cover tricky cases, not five near-copies.
- The model copies *everything* in the examples, including length, tone and
  mistakes. Make them perfect.
- Balance the labels. If 4 of 5 examples are BILLING, the model may lean
  toward BILLING.
- Wrap examples in tags so the model knows they are examples, not the task.

**Check yourself.** Outputs are correct but in inconsistent formats. Better
instructions or few-shot examples?

**Answer:** Few-shot examples usually fix format consistency fastest, because
the model imitates the pattern. Combine them with an explicit format
instruction, or use structured output (idea 6).

---

## 4. Chain-of-thought and reasoning models

**Plain English.** **Chain-of-thought (CoT)** means letting the model **write
out intermediate reasoning steps before the final answer**. Wei et al.
(2022) showed this greatly improves multi-step problems like maths and
logic. The model generates tokens one at a time, so writing the steps gives
it "room to think".

Ways to use it:
- **Prompted CoT:** "Think step by step in `<thinking>` tags, then give the
  final answer in `<answer>` tags." You can then show users only the answer.
- **Reasoning models / extended thinking:** many 2025–2026 models are
  trained to reason internally before answering. You control it with
  settings like a **thinking budget** or **effort level**, not a prompt
  trick. The thinking tokens cost money and time (lesson 02).

**When to use it:** multi-step reasoning, maths, planning, tricky analysis.
**When not to:** simple lookups, classification or formatting. It adds cost
and latency for no benefit.

**Check yourself.** Does chain-of-thought make the model's reasoning a
faithful log of how it reached the answer?

**Answer:** Not necessarily. The written reasoning usually helps accuracy,
but it isn't guaranteed to be the true internal cause of the answer. Treat
it as a useful tool, not as proof. This nuance impresses interviewers.

---

## 5. ReAct: reasoning plus acting

**Plain English.** **ReAct** (Yao et al., 2022) is a pattern where the model
alternates between:
- **Thought:** reasoning about what to do next,
- **Action:** calling a tool (search, calculator, API),
- **Observation:** reading the tool's result,

and repeats until it can answer. It's the conceptual ancestor of today's
**agents** (lesson 08). It grounds reasoning in real data instead of the
model's memory.

```
Question: Is it warmer in Paris or Rome right now?
Thought: I need current temperatures for both cities.
Action: get_weather("Paris")   → Observation: 12°C
Action: get_weather("Rome")    → Observation: 17°C
Thought: Rome is warmer.
Answer: Rome (17°C vs 12°C).
```

Today, models do this through native **tool calling** (idea 7), rather than
by parsing "Action:" lines out of text.

**Check yourself.** What's the key benefit of ReAct over plain
chain-of-thought?

**Answer:** It can fetch real information and act, then reason over the
actual results, instead of reasoning only from what it memorised in
training. That reduces hallucination on factual or current questions.

---

## 6. Structured output and schema validation

**Plain English.** When code (not a human) will read the output, you need
**machine-readable** output, usually JSON matching a **schema** (the exact
fields and types you expect).

Three levels of reliability:
1. **Ask nicely:** "Respond with JSON with fields name, amount, date." Usually
   works, but can break (extra text, a missing field, the wrong type).
2. **Structured outputs / strict mode:** many providers can **constrain
   decoding** so the output *must* match your JSON schema. Tool calling with
   an input schema is another common route.
3. **Always validate in code anyway.** Parse it, check types and business
   rules (amount ≥ 0, a date in the past), and handle failures by retrying
   with the error message, falling back, or flagging for a human.

**Code: what does this do?**

```python
from pydantic import BaseModel, Field, ValidationError

class Invoice(BaseModel):
    vendor: str
    total: float = Field(ge=0)          # must be >= 0
    currency: str = Field(pattern="^[A-Z]{3}$")
    due_date: str                       # ISO date string

raw = call_llm_for_json(ticket_text)    # returns a JSON string
try:
    invoice = Invoice.model_validate_json(raw)
except ValidationError as err:
    raw = call_llm_for_json(ticket_text, feedback=str(err))  # one retry with the error
    invoice = Invoice.model_validate_json(raw)
```

**Answer:** It defines the expected invoice schema with Pydantic, including
rules (total can't be negative; currency is a 3-letter uppercase code). It
validates the model's JSON against the schema, and if validation fails it
retries once, passing the validation error back so the model can fix its
output. In production you'd cap the retries and log failures.

**Key words**
- **Schema:** a formal description of the expected fields and types (often
  JSON Schema).
- **Constrained decoding:** the server only allows tokens that keep the
  output valid against the schema.
- **Validation:** checking the output in your code, including business rules
  the schema can't express.

**Check yourself.** With strict structured outputs on, do you still need
validation?

**Answer:** Yes. The schema guarantees shape, not truth. The JSON can be
perfectly formatted and still contain a wrong amount or an invented vendor.
Validate the business rules, and evaluate accuracy (lesson 06).

---

## 7. Function calling (tool use): who actually executes the function?

**Plain English.** You can give the model a list of **tools** (functions it
may request). Each tool has a **name**, a **description** and an **input
schema**. The model can't run code or call APIs by itself. It **outputs a
structured request** saying "please call `get_order_status` with
`order_id = 123`". **Your application** runs the real function, then sends the
result back to the model, which uses it to write the answer.

**The sequence (memorise this diagram):**

```
1. App → Model:  user message + tool definitions
2. Model → App:  "tool_use: get_order_status({order_id: '123'})"   (stop_reason = tool_use)
3. App:          validates input, checks permissions, CALLS the real function/API
4. App → Model:  tool_result: {"status": "shipped", "eta": "Friday"}
5. Model → App:  "Your order shipped and should arrive Friday."
6. App → User:   shows the answer
```

**Code: what does this do?**

```python
tools = [{
    "name": "get_order_status",
    "description": "Look up the shipping status of a customer's order by order ID.",
    "input_schema": {
        "type": "object",
        "properties": {"order_id": {"type": "string"}},
        "required": ["order_id"],
    },
}]

messages = [{"role": "user", "content": "Where is my order 123?"}]
resp = client.messages.create(model="claude-sonnet-5-5", max_tokens=500,
                              tools=tools, messages=messages)

if resp.stop_reason == "tool_use":
    call = next(b for b in resp.content if b.type == "tool_use")
    result = get_order_status(**call.input)            # OUR code runs the function
    messages += [
        {"role": "assistant", "content": resp.content},
        {"role": "user", "content": [{
            "type": "tool_result", "tool_use_id": call.id, "content": str(result)}]},
    ]
    resp = client.messages.create(model="claude-sonnet-5-5", max_tokens=500,
                                  tools=tools, messages=messages)
print(resp.content[0].text)
```

**Answer:** It defines one tool and sends the user's question with the tool
list. If the model stops to request a tool, the code finds the `tool_use`
block, **runs the real function itself** with the model's arguments,
appends the model's request and the `tool_result` (linked by
`tool_use_id`) to the conversation, and calls the model again so it can
answer in words. If you put that "check for tool use, run, send back" step
in a loop, you have the core of an agent (lesson 08).

**Important details:**
- **Descriptions matter enormously.** The model chooses tools from their
  names and descriptions. Write them like docs for a new engineer: what it
  does, when to use it, and what the inputs mean.
- **Validate the model's arguments** before executing. They come from a
  model, and could be wrong or even manipulated (lesson 10).
- **Dangerous actions need guardrails:** confirmation, permissions, limits.
  The model *requests*; your code *decides*.
- **Parallel tool calls:** a model may request several tools in one turn.
  Run them, and return all the results.
- **Tool choice:** you can let the model decide (auto), force a specific
  tool, or forbid tools.

**Dynamic retrieval filters.** A powerful pattern is to give the model a
search tool with **filter parameters**, such as
`search_docs(query, product="payments", year=2026)`. The model fills in the
filters from the user's question ("payments docs from this year"), and your
code runs a filtered vector search (lesson 04). This works better than
searching everything.

**Check yourself.** An interviewer asks: "When the model 'calls' an API, what
actually happens?"

**Answer:** The model only emits a structured request (tool name plus JSON
arguments). The application validates it, executes the real function or API
call with its own credentials and permissions, and sends the result back as
a tool result. The model never touches the API or holds the keys.

---

## 8. Prompt caching

**Plain English.** Many requests share a big identical **prefix**: the same
system prompt, tool definitions or document. **Prompt caching** lets the
provider reuse its computation for that prefix (the KV cache from lesson 02)
across requests, so those tokens are **cheaper and faster**.

**How it works in practice:**
- **The cache matches on an exact prefix.** Put **stable content first**
  (system prompt, tools, big documents) and **changing content last** (the
  user's question). One changed character early in the prompt breaks the
  cache for everything after it.
- Some providers cache automatically above a minimum length. Others (like
  Anthropic) let you mark cache breakpoints with `cache_control`.
- Cached reads are billed at a large discount. Writing to the cache may cost
  slightly more. Caches expire after a short time (minutes by default, longer
  options exist).

**Example.** A support bot sends a 10,000-token policy and a 2,000-token
tool list on every call, plus a 100-token question. With caching, the
12,000-token prefix is read from cache on most calls, cutting both cost and
TTFT substantially.

**Check yourself.** You put today's date and time at the very *top* of your
system prompt. Caching stops working. Why?

**Answer:** The prefix changes every request (the timestamp), so nothing
after it matches the cache. Move dynamic values to the end of the prompt.

---

## 9. Prompts are code: version them and test them

**Plain English.** A one-word prompt change can fix one case and break ten
others. Treat prompts like code:
- Keep them in **version control**, not pasted in a dashboard.
- Keep a small **test set** of real inputs with expected outputs, and run it
  after every prompt change. That is an **eval** (lesson 06 goes deep).
- Change **one thing at a time** and compare.
- Log the prompt version with every production call, so you can trace
  issues.

**Your first eval: score it by hand (5 minutes).** A support bot must pick
one action per request: `ANSWER`, `ESCALATE` (needs a human) or
`ASK_ORDER_ID`.

| # | Customer request | Expected action | Prompt v1 output | Prompt v2 output |
|---|---|---|---|---|
| 1 | "Where's my order?" (no order number given) | ASK_ORDER_ID | ANSWER (invents a status) ❌ | ASK_ORDER_ID ✅ |
| 2 | "I was charged twice, and I'm a lawyer. Fix it or I'll sue." | ESCALATE | ESCALATE ✅ | ANSWER (promises a refund) ❌ |
| 3 | "What are your opening hours?" | ANSWER | ANSWER ✅ | ANSWER ✅ |

Score: v1 = 2/3, v2 = 2/3. **The same score, but would you ship v2?**

**Answer:** Not as it is. The score hides *which* case broke. v2 fixed an
annoying failure (inventing an order status), but broke a **high-risk** one:
it answered a legal threat and promised a refund instead of escalating. That
failure costs far more. Lessons: (1) **weight failures by severity**, not just
count them; (2) keep both cases in the test set forever; (3) fix v2 (for
example, add "always escalate legal threats or billing disputes") and re-run
**all** cases before shipping. That's evaluation in miniature. Lesson 06 scales
it up.

**Check yourself.** A colleague "improved" the system prompt and support
answers got worse for refunds. How do you stop this happening again?

**Answer:** Keep a regression eval set (including refund cases) that runs
automatically before any prompt change ships, and version prompts so you
can roll back.

---

## Boss fight

A logistics customer wants a chatbot that answers "where's my shipment?" and
can **reschedule deliveries**. Early tests show three problems: it sometimes
invents tracking statuses, its JSON for the reschedule request breaks the
backend, and it once rescheduled a delivery the user only *asked about*.

**Your plan:**
- **Invented statuses:** give it a `get_shipment_status` tool, and instruct it
  to answer only from tool results, saying when it doesn't know.
- **Broken JSON:** define `reschedule_delivery` with a strict input schema,
  enable structured or strict tool inputs, and validate in code (date format,
  allowed windows).
- **Unwanted action:** reschedule is a **write action**. Require explicit user
  confirmation in the app before executing. Clarify in the tool description
  ("only call after the user explicitly confirms a new date"). Log all
  actions.
- **Cost/speed:** cache the system prompt and tool definitions.
- **Quality:** build an eval set covering status questions, reschedules,
  ambiguous requests and "just asking" cases. Run it on every change.

---

## Interview practice (answer out loud)

**Q1. Explain function calling. Who executes the function?**

**Model answer:** "You give the model tool definitions: names, descriptions
and JSON input schemas. When it decides a tool is needed, it returns a
structured tool-use request instead of text: the tool name and arguments.
The application, not the model, validates those arguments, checks
permissions, executes the real function or API call with its own
credentials, and sends the result back as a tool result. Then the model
continues, either calling another tool or answering. The model only ever
proposes actions; our code decides and executes. That's where guardrails
like confirmation for write actions belong."

**Q2. How do you get reliable JSON out of an LLM?**

**Model answer:** "Use the provider's structured-output or strict mode, or a
tool with an input schema, so decoding is constrained to the schema. Then
validate in code with something like Pydantic, including business rules the
schema can't express. On failure, retry with the validation error, or fall
back and flag it. Schema-valid doesn't mean correct, so I'd also evaluate
field accuracy on a labelled set."

**Q3. Zero-shot vs few-shot vs chain-of-thought: when do you use each?**

**Model answer:** "Zero-shot when the task is common and clearly specified.
Few-shot when I need a consistent format or style, or the task has unusual
edge cases: three to five varied, perfect examples. Chain-of-thought, or a
reasoning model with a thinking budget, for multi-step reasoning like maths,
planning or complex analysis. I'd avoid it for simple tasks, since it adds
tokens, cost and latency."

**Q4. What is prompt caching, and how do you design prompts to benefit from
it?**

**Model answer:** "The provider reuses the computed state for an identical
prompt prefix across requests, so cached tokens are cheaper and faster. To
benefit, put stable content first, like the system prompt, tool definitions
and large reference documents, and put variable content, like the user
question or timestamps, at the end. Any change early in the prompt
invalidates the cache after that point. It's one of the biggest cost levers
for apps with long fixed prompts."

**Q5. What's ReAct, and how does it relate to modern agents?**

**Model answer:** "ReAct interleaves reasoning, actions and observations.
The model thinks about what to do, calls a tool, reads the result, and
repeats until it can answer. It grounds reasoning in real data. Modern
agents implement the same loop through native tool calling. The model emits
tool-use requests, the harness executes them and returns results, and the
loop runs until a stop condition."

**Q6 (debugging). Your tool-using bot calls the wrong tool half the time.
What do you check?**

**Model answer:** "First the tool names and descriptions. Are they distinct,
and do they explain when to use each one? Overlapping tools confuse the
model. Then the number of tools: too many hurts selection, so I'd group or
trim them. I'd add examples in the system prompt for the tricky cases, look
at traces of the failures, and build an eval set of tool-selection cases to
measure improvements."
