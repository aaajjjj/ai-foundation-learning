---
id: 09-models-apis-serving-cost
group: 5
title: "Choosing, calling and serving models (and what it costs)"
status: draft
reviewed: 2026-12-06
sources:
  - name: Anthropic API docs (Messages, errors, rate limits, batches)
    url: https://docs.anthropic.com/en/api/overview
    version: checked 2026-12
  - name: OpenAI API docs (Responses API, error codes, rate limits)
    url: https://platform.openai.com/docs/api-reference
    version: checked 2026-12
  - name: Open Source Initiative, Open Source AI Definition 1.0
    url: https://opensource.org/ai/open-source-ai-definition
    version: October 2024
  - name: vLLM documentation (PagedAttention, continuous batching)
    url: https://docs.vllm.ai/
    version: checked 2026-12
  - name: Kwon et al., "Efficient Memory Management for LLM Serving with PagedAttention"
    url: https://arxiv.org/abs/2309.06180
    version: SOSP 2023
  - name: Hugging Face docs (Hub, Inference Providers, Transformers.js); Ollama docs; OpenRouter docs
    url: https://huggingface.co/docs
    version: checked 2026-12
  - name: Chip Huyen, AI Engineering, chapter 9 (inference optimization), free notes in aie-book
    url: https://github.com/chiphuyen/aie-book
    version: repo checked 2026-12-05
---

# Lesson 09: Choosing, calling and serving models (and what it costs)

You don't need to open any link above. This lesson is the whole lesson.
How to pick a model, call it robustly (auth, errors, rate limits, retries),
run it yourself if needed (GPUs, quantization, batching, vLLM), keep costs
down, and wrap it all in a simple backend. These are everyday FDE skills.

**Short on time (10 minutes)?** Read ideas 6–7, then close the lesson and explain out loud how to retry a 429 error correctly, and three ways to cut a large LLM bill.

## Guide for NotebookLM (how to use this source)

Follow the course rules in source 00. For this lesson:
- **Video plan (10–14 min):** a hook ("Your demo used the biggest model.
  Now it's 100,000 requests a day. What changes?"). Use the **model
  selection scorecard** (idea 3), the **request/response anatomy** (idea 5),
  the **retry-with-backoff timeline** (idea 6), and the **GPU memory
  arithmetic** (idea 9) as visuals. End with the API vs self-hosting
  decision tree.
- **Quiz focus:** open-weight vs open-source licensing, picking models for
  scenarios, error codes and retries, rate limits, GPU memory maths,
  quantization trade-offs, cost calculations, routing. Include the code
  snippets.
- **Debate idea:** "Hosted frontier API vs self-hosted open-weight model."
- **Customize text for Video:** *"Teach only lesson 09. Use the model
  scorecard, the retry timeline and the GPU memory arithmetic. End with
  the API vs self-hosting decision rule and an interview recap."*

---

## 1. Proprietary, open-weight, open-source; hosted vs self-hosted

**Plain English.**
- **Proprietary (closed) models:** you can only use them through the
  provider's API or cloud partners. Weights are secret. Examples: Claude
  (Anthropic), GPT and o-series reasoning models (OpenAI), Gemini (Google).
- **Open-weight models:** the **weights are downloadable**, so you can run
  them yourself, **under a licence that may restrict use**. Examples (licences
  vary by version; always read them): Llama (Meta's community licence has
  conditions), Gemma (Google's terms), Qwen (Alibaba; many versions Apache
  2.0), DeepSeek (several releases MIT-licensed), Mistral (some Apache 2.0,
  some commercial licences), Cohere's open-weight Command models (often
  non-commercial).
- **Open-source AI** (strict sense, per the Open Source Initiative's 2024
  definition): weights *plus* code *plus* enough information about the
  training data to study, modify and rebuild it, under terms that allow any
  use. Most "open" LLMs are **open-weight, not fully open-source**.

**Hosted vs self-hosted:**
- **Hosted:** someone else runs the model and you call an API. That could be
  the model maker, a cloud (AWS Bedrock, Google Vertex AI, Azure), or an
  inference provider serving open models (for example Together, Fireworks,
  Groq, or Hugging Face Inference Providers).
- **Self-hosted:** you run the weights on your own GPUs (cloud VMs, on-prem,
  or a laptop for small models).

**Key words**
- **Weights:** the learned numbers that make up the model.
- **Licence:** legal terms for using the weights: commercial use, user
  limits, attribution, acceptable use.
- **Inference provider:** a company that hosts models and sells API access.

**Check yourself.** A model's weights are on Hugging Face under a licence that
bans commercial use. Is it "open source"?

**Answer:** No. It's open-weight with a restrictive licence. Using it in a
commercial product would violate the licence. Always check licence terms
before choosing a model for a customer.

---

## 2. Reasoning models and test-time compute

**Plain English.** **Reasoning models** (for example OpenAI's o-series, and
extended or adaptive thinking modes in Claude, Gemini and DeepSeek's R-series)
**spend extra tokens thinking** before answering. Using more computation at
inference time to get better answers is called **test-time compute**.

- **Better at:** multi-step maths, coding, planning, tricky analysis, agentic
  tasks.
- **Costs:** more output tokens (thinking is usually billed as output),
  higher latency, sometimes fixed sampling settings.
- **Controls:** a thinking budget or effort level (low/medium/high).
- **Use them where accuracy on hard problems matters.** Use fast,
  non-reasoning modes for simple classification, extraction and chat.

**Check yourself.** You use a high-effort reasoning model to classify support
tickets into 5 categories. What's wrong?

**Answer:** Overkill. Classification is simple, so you pay for thinking tokens
and latency with no gain. Use a small fast model (or even embeddings plus a
classifier), and keep reasoning models for genuinely hard steps.

---

## 3. How to choose a model: the scorecard

| Criterion | Questions to ask |
|---|---|
| **Capability** | Does it pass *our* eval set? Reasoning, coding, tool use, long context, languages? |
| **Modality** | Text only, or images, audio, video, PDFs? |
| **Context window** | Big enough for our prompts plus retrieved context? |
| **Latency** | TTFT and tokens/sec at our prompt sizes? |
| **Cost** | Price per million input/output tokens × our expected volume? Caching and batch discounts? |
| **Privacy and compliance** | Data retention, training on our data (usually off for APIs), region/residency, certifications, on-prem need? |
| **Licensing** | Commercial use allowed? Restrictions? |
| **Reliability** | Rate limits, uptime, regional availability, deprecation schedule? |
| **Ecosystem** | SDKs, structured outputs, tool calling, cloud availability? |

**Benchmarks vs your evals.** Public leaderboards (and human-preference
arenas) are a starting filter, but benchmarks can be **contaminated** (the
test data leaked into training) and rarely match your domain. **Decide with
your own eval set** (lesson 06).

**Common pattern:** prototype with a top frontier model to prove the task is
possible, build evals, then test smaller or cheaper models against the same
evals to cut cost and latency.

**Check yourself.** A hospital wants an assistant over patient notes and
insists data never leaves their network. What does that imply?

**Answer:** A self-hosted model (likely open-weight) on their own
infrastructure, or a provider deployment that meets their data residency and
compliance requirements, if policy allows. Licence, hardware and evals then
decide which model.

---

## 4. HTTP APIs vs SDKs

**Plain English.** Every LLM API is ultimately **HTTP requests with JSON**. An
**SDK** (software development kit) is a library that wraps those requests:
auth, retries, streaming, types. Use SDKs in production, but understand the
raw HTTP for debugging.

**Raw HTTP example (Anthropic Messages API):**

```bash
curl https://api.anthropic.com/v1/messages \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2023-06-01" \
  -H "content-type: application/json" \
  -d '{"model": "claude-sonnet-5-5", "max_tokens": 200,
       "messages": [{"role": "user", "content": "Hello"}]}'
```

Other providers differ in details. OpenAI uses an `Authorization: Bearer
$OPENAI_API_KEY` header and the Responses API (`/v1/responses`), and Gemini
has its own API and SDK.

**OpenAI-compatible APIs.** Many providers and local servers (vLLM, Ollama,
LM Studio, many inference providers) accept the **OpenAI-style Chat
Completions format**. That means you can often switch backends by changing
the **base URL, API key and model name** in the same client code. Handy for
comparisons and fallbacks. Watch for small feature differences (tool
calling, structured output support).

**Aggregators and hubs:**
- **OpenRouter:** one API and key for hundreds of models from many providers,
  with routing and fallbacks. Great for comparing models quickly.
- **Hugging Face Hub:** where open models live (model cards, licences).
  **Inference Providers** let you call many hosted open models through
  Hugging Face. **Transformers** (Python) runs models locally.
  **Transformers.js** runs smaller models **in the browser**.
- **Ollama and LM Studio:** run open models **locally on your laptop** with a
  simple CLI or app, exposing a local OpenAI-compatible API. Great for
  privacy, offline work and experiments.

**Code: what does this do?**

```python
from openai import OpenAI

backends = {
    "local":  OpenAI(base_url="http://localhost:11434/v1", api_key="ollama"),     # Ollama
    "router": OpenAI(base_url="https://openrouter.ai/api/v1",
                     api_key=os.environ["OPENROUTER_API_KEY"]),
}
for name, client in backends.items():
    r = client.chat.completions.create(
        model=MODEL[name],
        messages=[{"role": "user", "content": "One sentence: what is a token?"}])
    print(name, r.choices[0].message.content, r.usage)
```

**Answer:** It uses one OpenAI-compatible client library to call two
different backends, a local Ollama server and OpenRouter, by changing only
the base URL, key and model name. It sends the same question to both and
prints each answer and its token usage. This is a quick way to compare models
(ideally on a full eval set). The keys come from environment variables.

---

## 5. Anatomy of a request and response

**Request:** model, messages or input, system instructions, `max_tokens`,
sampling settings (temperature, top-p), tools, response format, streaming
flag, metadata (for example a user ID for abuse monitoring).

**Response:** the content blocks (text, tool-use requests), the **stop
reason**, the **usage** (input, output and cached tokens), and the model and
request IDs.

**Always:**
- **Check the stop reason** (truncation? tool use?).
- **Log the usage and request ID** (cost tracking, provider support tickets).
- **Set timeouts** on every call.

---

## 6. Errors, rate limits and retries

**Common HTTP status codes:**

| Code | Meaning | What to do |
|---|---|---|
| 400 | Bad request (invalid params, too many tokens) | Fix the request; **don't retry as-is** |
| 401 / 403 | Bad API key / not permitted | Fix credentials or permissions; don't retry |
| 404 | Wrong model name or endpoint | Fix it |
| 413 | Request too large | Shrink the input |
| **429** | **Rate limited** (too many requests or tokens) | **Retry with backoff**; respect the `retry-after` header |
| 500 / 502 / 503 | Server error | Retry with backoff |
| 529 (Anthropic) / overloaded | Provider temporarily overloaded | Retry with backoff; consider a fallback model |

**Rate limits** are usually measured in **requests per minute** and **tokens
per minute** (sometimes input and output separately), and they vary by
account tier. A burst of long prompts can hit token limits even at low
request counts.

**Retries done right:**
- Retry only **transient** errors (429, 5xx, timeouts, connection errors).
- **Exponential backoff:** wait 1 s, 2 s, 4 s, 8 s…, with a cap.
- **Jitter:** add randomness so thousands of clients don't retry at the same
  instant (the thundering herd).
- **Respect `retry-after`** when the server sends it.
- **Cap the attempts** (for example 5), then fail gracefully or fall back.
- **Idempotency:** for actions with side effects, make retries safe (for
  example idempotency keys) so a retried "charge customer" doesn't charge
  twice.
- Official SDKs include sensible retries. Know how to configure them.

**Code: what does this do?**

```python
import random, time

RETRYABLE = {429, 500, 502, 503, 529}

def call_with_retries(send, max_attempts=5, base=1.0, cap=30.0):
    for attempt in range(max_attempts):
        try:
            return send()
        except ApiError as e:
            if e.status not in RETRYABLE or attempt == max_attempts - 1:
                raise                                  # permanent error or out of attempts
            wait = e.retry_after or min(cap, base * 2 ** attempt)
            time.sleep(wait + random.uniform(0, wait / 2))   # backoff + jitter
```

**Answer:** It retries a request only for transient errors (rate limits,
server errors, overload). It waits exponentially longer each time (1, 2, 4,
8 s… capped at 30 s), or uses the server's `retry-after` if given, plus random
jitter. It re-raises immediately for permanent errors like 400 or 401, and
after the last attempt.

**Check yourself.** Your batch job fails with 429s at night when it fires
10,000 requests at once. Two fixes?

**Answer:** (1) Throttle with a concurrency limit or token-bucket rate
limiter, plus backoff with jitter. (2) Use the provider's **batch API** for
non-urgent bulk jobs. It's designed for this, and it's usually much
cheaper.

---

## 7. Cost engineering

**Levers, roughly in order of impact:**
1. **Right-size the model:** small or fast models for easy tasks, frontier
   models for hard ones.
2. **Model routing / cascades:** a cheap model handles a request first, and
   it escalates to a bigger model only if confidence is low or a check fails.
   A router can also classify requests to pick the model.
3. **Prompt caching** for stable prefixes (lesson 03).
4. **Shorter context:** retrieve, don't stuff; trim history (lessons 05, 07).
5. **Shorter outputs:** concise formats, `max_tokens`, and controlled
   thinking budgets.
6. **Batch APIs** for offline work (often around half price).
7. **Response or semantic caching:** reuse answers for repeated questions.
8. **Distillation or fine-tuning a smaller model** for a narrow
   high-volume task (lesson 13).
9. **Self-hosting** at very high, steady volume (idea 10).

**Worked example.** 1M requests/month, 3,000 input + 400 output tokens each.
With illustrative prices of $3/M input and $15/M output:
- Input: 3,000M tokens × $3/M = $9,000. Output: 400M × $15/M = $6,000. Total
  **$15,000/month**.
- Cache 2,500 of the input tokens at 90% off: the input drops to about
  $2,250 + $1,500 = $3,750 → total ≈ **$9,750**.
- Route 70% of traffic to a model 5× cheaper: total drops roughly to
  **$4,000–5,000**.

**Track unit economics:** cost per request, per user, per successful task.
Compare that to the value created. That's how you talk to customers and
executives.

**Check yourself.** 80% of your support questions are simple FAQs. How do you
cut cost without hurting the hard 20%?

**Answer:** Route: classify each request, send FAQs to a small cheap model
(with retrieval and caching), and escalate complex or low-confidence cases to
the frontier model. Verify with evals on both segments.

---

## 8. Backend basics around a model call

**Plain English.** An LLM feature is a normal web service with some special
needs:
- **A small web API** (for example FastAPI in Python) that receives the user
  request, calls the model and returns the result.
- **Async I/O:** LLM calls take seconds, so use async code so one server can
  handle many waiting requests.
- **Streaming to the browser:** relay tokens with Server-Sent Events (SSE) or
  WebSockets.
- **Queues and background workers** for long jobs (document ingestion, batch
  summarisation, long agent runs). The API returns a job ID, a worker
  processes it, and the client polls or gets notified.
- **Secrets** from environment variables or a secret manager. Never in code
  or in prompts.
- **Timeouts, retries, rate limiting per user, and logging/tracing.**

**Code: what does this do?**

```python
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
import anthropic

app = FastAPI()
client = anthropic.AsyncAnthropic()          # key from ANTHROPIC_API_KEY env var

@app.post("/chat")
async def chat(body: dict):
    async def tokens():
        async with client.messages.stream(
            model="claude-sonnet-5-5", max_tokens=800,
            messages=[{"role": "user", "content": body["message"]}],
        ) as stream:
            async for text in stream.text_stream:
                yield f"data: {text}\n\n"                    # Server-Sent Events format
    return StreamingResponse(tokens(), media_type="text/event-stream")
```

**Answer:** It's a minimal async web endpoint. A POST to `/chat` with a
message starts a streaming model call and relays each text chunk to the
browser as Server-Sent Events, so the user sees the answer appear live.
The async client lets the server handle many concurrent chats while waiting
on the model. A production version adds auth, input validation, rate
limiting, history, tracing and error handling.

---

## 9. Serving models yourself: GPU memory arithmetic

**Plain English.** To self-host, the model must fit in GPU memory (VRAM).
**Memory ≈ weights + KV cache + overhead.**

**Weights:** parameters × bytes per parameter.
- FP16/BF16 = 2 bytes per parameter. INT8 = 1 byte. 4-bit ≈ 0.5 byte.
- **8B model at FP16:** 8B × 2 = **~16 GB**. At 4-bit: **~4–5 GB** (fits a
  laptop).
- **70B model at FP16:** **~140 GB** (multiple GPUs). At 4-bit: **~35–40 GB**.

**KV cache:** grows with **context length × batch size** (and the model's
layers and dimensions). Long contexts and many concurrent users can need as
much memory as the weights.

**Quantization:** storing weights (and sometimes activations or the KV cache)
in fewer bits. It saves memory and often speeds up inference, at some
quality cost. That cost is usually small at 8-bit and noticeable for some
tasks at 4-bit or lower. **Evaluate it on your tasks.** Common formats include
GGUF (llama.cpp/Ollama), GPTQ, AWQ and FP8.

**Throughput techniques:**
- **Continuous batching:** the server mixes many users' requests into the
  same GPU passes and adds new requests as others finish, for much higher
  throughput.
- **PagedAttention (vLLM):** manages the KV cache in small pages like virtual
  memory, reducing waste so more requests fit.
- **Speculative decoding:** a small draft model proposes several tokens, and
  the big model verifies them in one pass. Faster output at the same quality.
- **Prefix caching:** reuse the KV cache for shared prompt prefixes.
- **Tensor parallelism:** split a large model across several GPUs.

**Serving engines:** **vLLM** (the popular open-source high-throughput
server), SGLang, Hugging Face TGI, NVIDIA TensorRT-LLM / NIM, llama.cpp and
Ollama for local use.

**Check yourself.** You must serve a 70B model to 50 concurrent users with
long contexts on one 80 GB GPU. Will FP16 work?

**Answer:** No. The weights alone are ~140 GB. Options: 4-bit quantization
(~35–40 GB of weights, leaving room for KV cache), multiple GPUs with
tensor parallelism, or a smaller model. Measure quality after quantizing.

---

## 10. Hosted API or self-host? The decision rule

**Choose a hosted API when:** you want the best models, fast time to market,
variable or uncertain volume, and no GPU operations team. This is the default
for most products and prototypes.

**Consider self-hosting (open-weight) when:**
- **Data can't leave** your environment (strict privacy, regulation,
  air-gapped).
- **Very high, steady volume** makes owning GPUs cheaper than per-token prices
  (do the maths, including engineers' time and idle GPUs).
- You need **custom fine-tuned models**, specific latency control, or offline
  operation.
- A smaller open model **passes your evals** for a narrow task.

**Hidden costs of self-hosting:** GPU availability, autoscaling, monitoring,
security patching, model updates, and keeping quality on par with fast-moving
hosted models.

**Check yourself.** A startup with 2 engineers and unpredictable traffic asks
whether to self-host Llama to save money. Your advice?

**Answer:** Almost certainly use a hosted API (a frontier model or a hosted
open model through an inference provider). With unpredictable volume and a
tiny team, idle GPUs and operations work cost more than the savings. Revisit
at high, steady volume or if data rules require it.

---

## Boss fight

A fintech customer's prototype uses the largest frontier model for
everything: classifying transactions, answering customer questions and
generating monthly reports. It costs $40k/month at pilot scale. It hits 429
errors every morning, and their compliance team now says customer data can't
go to external APIs for one EU product line.

**Your plan:**
- **Cost:** route classification to a small model or an embeddings
  classifier, cache the long system prompts, run monthly reports through the
  batch API, and cascade customer questions (small model first, escalate when
  unsure). Verify each change with evals.
- **429s:** a token-bucket rate limiter with a concurrency cap, backoff with
  jitter, spreading the morning batch, batch APIs, and requesting a
  higher tier.
- **EU data constraint:** a self-hosted open-weight model (check its licence
  allows commercial use) in their EU environment, served with vLLM, quantized
  if needed after evals, or a compliant regional deployment if compliance
  approves.
- **Present** unit economics before and after (cost per transaction and per
  conversation) and latency percentiles.

---

## Interview practice (answer out loud)

**Q1. Open-weight vs open-source vs proprietary: what's the difference, and
why does it matter for a customer?**

**Model answer:** "Proprietary models are API-only with secret weights.
Open-weight models publish downloadable weights under a licence that may
restrict use, like commercial limits. Open-source in the strict OSI sense
also includes the code and training-data information needed to rebuild
the model, under permissive terms, and few LLMs meet that. For a customer it
determines whether they can self-host for privacy, what they're legally
allowed to do commercially, and who carries the operational burden."

**Q2. How do you choose a model for a new use case?**

**Model answer:** "Build a small eval set from real examples first. Then
score candidates on capability against those evals, modality, context needs,
latency, cost at expected volume, privacy and compliance, licensing, and
reliability. I usually prove feasibility with a top model, then test cheaper
models on the same evals and pick the cheapest that meets the quality bar,
often with routing so hard cases still get the strong model."

**Q3. How should a client handle LLM API errors and rate limits?**

**Model answer:** "Classify errors. Don't retry 400s or auth errors. Retry
429s, 5xx and overload errors with exponential backoff and jitter, respect
`retry-after`, cap the attempts, then fall back or fail gracefully. Set
timeouts, make side-effecting operations idempotent, and throttle proactively
with a rate limiter. Bulk work goes to batch APIs. Log request IDs and usage
for every call."

**Q4. What determines GPU memory needs when self-hosting an LLM?**

**Model answer:** "The weights, which are parameters times bytes per
parameter, so a 70B model is about 140 GB at FP16 or roughly 35–40 GB at
4-bit, plus the KV cache, which grows with context length and the number
of concurrent sequences, plus overhead. Quantization cuts weight memory with
some quality loss I'd measure. Serving engines like vLLM use continuous
batching and PagedAttention to fit more concurrent requests."

**Q5. How do you reduce LLM costs in production?**

**Model answer:** "Right-size models and route by difficulty with cascades.
Use prompt caching for stable prefixes, trim context with retrieval and
history compaction, constrain output length and thinking budgets, use batch
APIs for offline work, and cache repeated answers. At very high steady
volume or under data constraints, consider distilling to a smaller model or
self-hosting. I track cost per successful task, not just per token."

**Q6. When would you self-host instead of using an API?**

**Model answer:** "When data can't leave the environment, when volume is high
and steady enough that GPUs beat per-token pricing after counting ops costs,
or when a fine-tuned smaller open model passes our evals for a narrow task.
Otherwise hosted APIs win on quality, speed to market and simplicity."
