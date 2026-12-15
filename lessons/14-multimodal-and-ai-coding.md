---
id: 14-multimodal-and-ai-coding
group: 10
title: "Multimodal AI and AI-assisted coding"
status: draft
reviewed: 2026-12-06
sources:
  - name: Hugging Face Audio Course (ASR with Whisper, TTS)
    url: https://huggingface.co/learn/audio-course
    version: checked 2026-12
  - name: Radford et al., "Robust Speech Recognition via Large-Scale Weak Supervision" (Whisper)
    url: https://arxiv.org/abs/2212.04356
    version: 2022
  - name: Dosovitskiy et al., "An Image is Worth 16x16 Words" (Vision Transformer)
    url: https://arxiv.org/abs/2010.11929
    version: ICLR 2021
  - name: Provider docs for vision, image generation and speech (Anthropic vision, OpenAI images/audio, Gemini image generation)
    url: https://docs.anthropic.com/en/docs/build-with-claude/vision
    version: checked 2026-12
  - name: C2PA (Coalition for Content Provenance and Authenticity)
    url: https://c2pa.org/
    version: checked 2026-12
  - name: Anthropic Academy, "Claude Code in Action"; Claude Code docs
    url: https://docs.anthropic.com/en/docs/claude-code/overview
    version: checked 2026-12
  - name: Andrej Karpathy, post coining "vibe coding" (February 2025)
    url: https://x.com/karpathy/status/1886192184808149383
    version: 2025-02-02
---

# Lesson 14: Multimodal AI and AI-assisted coding

You don't need to open any link above. This lesson is the whole lesson.
Part 1 covers AI beyond text: **images** (understanding and generation),
**video**, **speech** (recognition and synthesis), and how to **evaluate**
each. Part 2 covers **AI-assisted coding**: how coding agents work,
"vibe coding" vs responsible use, and the tools.

**Short on time (10 minutes)?** Read ideas 1 and 9, then close the lesson and explain out loud how an image becomes tokens, and the loop a coding agent runs until its tests pass.

## Guide for NotebookLM (how to use this source)

Follow the course rules in source 00. For this lesson:
- **Video plan (10–12 min, or two videos):** a hook ("A model reads a crumpled
  receipt photo and fills in an expense form. How does an image become
  tokens?"). Visuals: an **image cut into patches → tokens** (idea 1),
  **diffusion denoising** frames from noise to picture (idea 3), the
  **voice agent pipeline** ASR → LLM → TTS with a latency budget (idea 6),
  and the **coding agent loop** (read → plan → edit → run tests → fix) (idea
  9).
- **Quiz focus:** how images become tokens and what they cost, vision
  limitations, diffusion basics, WER and other modality metrics, cascaded vs
  native voice agents, provenance and watermarking, coding agent workflows,
  vibe coding risks. Include the code snippets.
- **Debate idea:** "Vibe coding: productivity revolution or tech-debt
  factory?"
- **Customize text for Video:** *"Teach only lesson 14. Part 1: images,
  video and speech with the patch, diffusion and voice-pipeline visuals.
  Part 2: how coding agents work and responsible AI-assisted coding. End
  with an interview recap."*

---

# Part 1: Multimodal AI

## 1. How models see: images become tokens

**Plain English.** A **multimodal** model handles more than one type of data
(text, images, audio, video). For images, the common approach (from the
**Vision Transformer**, "An Image is Worth 16x16 Words") is:
1. **Cut the image into small square patches** (like tiles).
2. Turn each patch into a vector with a **vision encoder**.
3. Feed those vectors into the language model **like tokens**, alongside the
   text tokens.

**Consequences for engineers:**
- **Images cost tokens.** Larger images mean more patches, more tokens, and
  more cost and latency. Providers resize images and document roughly how
  many tokens an image uses.
- **Resolution matters.** Tiny text in a downscaled image becomes unreadable.
  Crop to the relevant region, or send at a resolution where the text is
  legible.

**Key words**
- **Multimodal:** works with multiple data types.
- **Vision encoder:** the part that turns pixels into vectors.
- **Patch:** a small square region of an image treated like a token.

**Check yourself.** Your receipt-reading feature misreads small totals, and
costs a lot per image. One change that may fix both?

**Answer:** Crop to the relevant area (for example the totals section) before
sending. That gives fewer tokens, so it's cheaper, and the text stays at a
legible resolution, so it's more accurate. Also test the resolution
settings.

---

## 2. Image understanding: uses and limits

**Great at:**
- **Documents:** invoices, receipts, forms, scanned PDFs → structured fields
  (combine with structured outputs, lesson 03). Often replaces traditional
  OCR pipelines.
- **Charts and screenshots:** explain a dashboard, read a UI, debug from an
  error screenshot.
- **Visual Q&A and description:** product photos, accessibility alt text,
  damage assessment for insurance (with human review).

**Known weaknesses:**
- **Precise counting** of many objects, exact spatial relationships and
  measurements.
- **Small or dense text**, rotated or blurry images.
- **Hallucinated details:** confidently describing things that aren't there.
- **Identifying real people:** providers often restrict it, for good privacy
  reasons.

**Code: what does this do?**

```python
import base64, anthropic

client = anthropic.Anthropic()
img_b64 = base64.standard_b64encode(open("receipt.jpg", "rb").read()).decode()

resp = client.messages.create(
    model="claude-sonnet-5-5", max_tokens=500,
    messages=[{"role": "user", "content": [
        {"type": "image", "source": {"type": "base64", "media_type": "image/jpeg", "data": img_b64}},
        {"type": "text", "text": "Extract merchant, date (YYYY-MM-DD), total and currency as JSON. "
                                 "Use null for anything unreadable."},
    ]}])
print(resp.content[0].text)
```

**Answer:** It reads a receipt photo, base64-encodes it, and sends it in one
message together with a text instruction to a vision-capable model. It asks
for specific fields as JSON, with `null` for unreadable values (an explicit
"I don't know" path that reduces hallucination). In production you'd use
structured outputs, validate the JSON (lesson 03), and evaluate field
accuracy on labelled receipts.

---

## 3. Image generation

**Plain English.** Two main families:
- **Diffusion models:** start from **random noise** and **gradually remove
  noise** step by step, guided by the text prompt, until an image emerges.
  Training teaches the model to predict and remove noise. Examples include
  Stable Diffusion and FLUX (open-weight families) and Google's Imagen.
- **Autoregressive / native multimodal generation:** the model generates image
  tokens much as it generates text tokens. It often follows complex
  instructions and renders text in images better. Examples include OpenAI's
  image models (the DALL·E line, succeeded by the GPT Image models) and
  Gemini's native image generation and editing (nicknamed "Nano Banana").

**Common capabilities:** text-to-image, **image editing** (change part of an
image with words), **inpainting** (fill a masked region), style transfer,
consistent characters or products across images.

**Engineering concerns:**
- **Cost and latency** are much higher than text. Cache results, and generate
  low-res drafts first.
- **Safety:** policies against harmful content, real-person likeness,
  copyrighted characters. Use moderation on prompts and outputs.
- **Provenance:** **C2PA** content credentials (metadata recording how
  content was made) and invisible **watermarks** (for example Google's
  SynthID) help identify AI-generated media. Many regulations (lesson 10)
  require labelling AI-generated content.

**Check yourself.** In one sentence, how does a diffusion model generate an
image?

**Answer:** It starts with pure noise and repeatedly removes a bit of noise,
guided by the text prompt, until a clean image matching the prompt remains.

---

## 4. Video understanding and generation

- **Understanding:** models sample **frames** (for example 1 frame per second)
  and process them as images over time, often with the audio track. Some
  models handle long videos in their large context windows. Uses include
  summarising meetings, searching footage, and checking compliance in
  recordings.
- **Limits:** fast actions between sampled frames can be missed, and long
  videos are token-heavy. Sample smartly, or use scene detection.
- **Generation:** text-to-video models (for example Google's Veo and OpenAI's
  Sora) create short clips. It is expensive, and has the same safety and
  provenance concerns as images, amplified by the risk of deepfakes.

**Check yourself.** A model "missed" a 0.3-second event in a 10-minute video.
Why might that be?

**Answer:** It probably sampled frames sparsely (for example 1 per second),
so the event fell between samples. Increase the frame rate for that segment,
or use event detection.

---

## 5. Speech recognition (speech-to-text)

**Plain English.** **ASR (automatic speech recognition)** turns audio into
text. **Whisper** (OpenAI, 2022) is a widely used **open** model trained on
680,000 hours of multilingual audio. It's robust to accents and noise and can
translate to English. Many hosted APIs offer newer transcription models,
including streaming and real-time options.

**Concepts:**
- **WER (word error rate):** the standard metric = (substitutions + deletions
  + insertions) ÷ the number of words in the reference. Lower is better.
- **Diarization:** working out **who spoke when** (speaker labels).
- **Streaming vs batch:** streaming gives partial results in real time (voice
  assistants); batch suits recordings and gives better accuracy.
- **Pitfalls:** domain jargon and names (fix with custom vocabulary or
  prompts), hallucinated text during silence (a known Whisper issue; use voice
  activity detection), and accents and noisy audio. Evaluate on *your* audio.

**Worked example (WER).** Reference: "please cancel my order today" (5
words). Transcript: "please cancel the order" → 1 substitution (my→the) + 1
deletion (today) = 2 errors → **WER = 2/5 = 40%**.

**Code: what does this do?**

```python
from transformers import pipeline

asr = pipeline("automatic-speech-recognition", model="openai/whisper-small")
result = asr("support_call.wav", return_timestamps=True)
print(result["text"])
for chunk in result["chunks"][:3]:
    print(chunk["timestamp"], chunk["text"])
```

**Answer:** It loads a small open Whisper model through the Hugging Face
`pipeline` helper, transcribes a local audio file, prints the full
transcript, then prints the first three segments with their start and end
timestamps. It runs locally, so the audio never leaves the machine, which is
useful for privacy-sensitive recordings.

---

## 6. Speech synthesis and voice agents

**TTS (text-to-speech)** turns text into natural speech, with choices of
voice, speed and emotion. **Voice cloning** can mimic a specific voice from
samples, which requires **explicit consent** and safeguards against fraud and
deepfakes.

**Voice agents:** two architectures:
- **Cascaded:** ASR → LLM → TTS. Modular (pick the best component for each
  step), easy to log and inspect text, but adds latency at each hop, and loses
  tone of voice.
- **Native speech-to-speech (real-time) models:** a single model hears audio
  and responds with audio. Lower latency, more natural turn-taking and
  emotion, but harder to control and inspect.

**Latency budget:** natural conversation needs responses in roughly **under a
second**. In a cascade, budget each part (end-of-speech detection + ASR +
LLM first token + TTS first audio), and **stream every stage**.

**Interruptions ("barge-in"):** users talk over the agent, so the system must
stop speaking and listen.

**Check yourself.** Your cascaded phone agent takes 2.5 seconds to start
replying. Name three ways to cut it.

**Answer:** Stream ASR partial results, use a faster or smaller LLM (or
caching) for the first-token response, and stream TTS so audio starts as soon
as the first words are generated. Also tune end-of-speech detection, or
consider a native real-time speech model.

---

## 7. Evaluating multimodal systems

| Modality | Typical metrics |
|---|---|
| Document/image extraction | **Field-level accuracy**, exact match per field; **CER** (character error rate) for OCR |
| Image understanding | Task accuracy on labelled images; hallucination checks |
| Image generation | **Human preference** (pairwise), prompt adherence, safety violations; automated scores like CLIP score |
| Speech recognition | **WER**, CER, diarization error rate, latency |
| Speech synthesis | **MOS** (mean opinion score from listeners), intelligibility, latency to first audio |
| Video | Event detection accuracy, timestamp accuracy, summary faithfulness |

**General rule:** build a labelled set from **your real data** (your
receipts, your call recordings, your accents). Public benchmarks rarely match
production conditions.

---

## 8. Direct SDK calls vs frameworks for multimodal

- **Direct SDK calls** (provider SDKs, Hugging Face `transformers` pipelines)
  give full control over image encoding, audio formats and token costs. They
  are best for learning and for fine-tuned performance.
- **LangChain / LlamaIndex** offer multimodal abstractions (for example
  multimodal RAG over PDFs with images) and connectors. They speed up
  prototypes, but check what's happening under the hood (resolution, token
  usage).

**Check yourself.** Why might a framework's multimodal RAG demo be expensive
in production?

**Answer:** It may send full-resolution page images or too many images per
query by default, using many tokens. Inspect the actual requests, crop or
resize, and retrieve fewer and more relevant images.

---

**📍 Session 1 task (multimodal).** A speech-to-text system transcribes an
insurance call with 2% word error rate, but reads the claim number
"CLM-48213" as "CLM-48218". Why does that one digit matter more than the
other 98%?

**Answer:** The claim number is the key to everything downstream: the
wrong claim is looked up, the wrong customer's data may be shown (a privacy
incident), and the payout goes to the wrong file. Average WER hides
**critical-field errors**. Measure the accuracy of key fields separately,
validate them (a checksum or lookup), and read them back to the caller to
confirm.

---

# Part 2: AI-assisted coding

## 9. From autocomplete to coding agents

**The evolution:**
1. **Autocomplete:** suggests the next lines as you type.
2. **Chat in the IDE:** ask questions, get code snippets.
3. **Agentic coding:** an agent that **reads your codebase, plans, edits
   multiple files, runs commands and tests, reads the errors, and iterates**
   until done, with your approval at key points.

**Tools (late 2026; all evolve fast):**
- **Claude Code** (Anthropic): an agentic coding tool in the terminal, IDEs,
  desktop and web. It is built on the same harness as the Claude Agent SDK.
- **Codex** (OpenAI): coding agent in the CLI, IDE and cloud.
- **Gemini CLI / Gemini Code Assist** (Google).
- **OpenCode:** an open-source terminal coding agent that works with many
  model providers.
- **Cursor:** an AI-first code editor with agent mode.
- **Replit (Agent):** a browser-based environment that builds and deploys apps
  from prompts, popular with non-developers.

**How a coding agent works (it's the harness from lesson 07):**

```
task → read instruction files (AGENTS.md / CLAUDE.md) → explore repo (search, read files)
     → plan → edit files → run tests/linters/build → read errors → fix → repeat
     → stop when tests pass / task done / budget hit → summarise changes for human review
```

- **Instruction files** (AGENTS.md, CLAUDE.md) give project conventions,
  commands and goals: persistent context.
- **Permissions:** approval before running commands, editing outside the
  project, or pushing code. **Sandboxes** limit the damage.
- **Tools:** file read/write, search, shell, web fetch, MCP servers (for
  example GitHub, databases), sub-agents for exploration.
- **Feedback:** tests and type checkers are the agent's ground truth.
  Projects with good tests get far better results from agents.

**Check yourself.** Why do coding agents perform much better in repositories
with good test suites?

**Answer:** Tests give the agent fast, objective feedback. It can verify its
changes and fix its own mistakes instead of guessing. That's environment
feedback (lesson 08).

---

## 10. Vibe coding vs responsible AI-assisted engineering

**Vibe coding:** a term Andrej Karpathy coined in February 2025 for building
software by describing what you want and **accepting AI-generated code
without really reading it**, "giving in to the vibes". It's great for
**throwaway prototypes, personal tools, hackathons and learning**.

**Risks when vibe-coded software reaches production:**
- **Security holes:** hard-coded secrets, missing auth checks, injection
  vulnerabilities.
- **Hallucinated or malicious dependencies:** agents may suggest packages
  that don't exist, which attackers can then register (sometimes called
  "slopsquatting"). Verify every new dependency.
- **Maintainability:** large, inconsistent code nobody understands.
- **Licensing:** generated code resembling licensed code.
- **Subtle bugs** that pass a quick demo.

**Responsible AI-assisted engineering:**
- Start with a **clear spec or plan**. Ask the agent to plan before coding.
- Work in **small, reviewable changes**. Read the diffs.
- **Tests first or alongside**; run CI on every change.
- Keep **humans accountable** for what's merged: code review, security
  review for sensitive areas.
- **Least-privilege** agent permissions, sandboxes, no production secrets in
  the agent's environment.
- Maintain good **instruction files** so the agent follows conventions.

**Check yourself.** An agent added a dependency called `fastjson-utils-pro`
that you've never heard of. What do you do?

**Answer:** Verify it before installing: does it exist on the official
registry, who maintains it, its download history and source? It could be
hallucinated or a typosquat or slopsquat. Prefer well-known, necessary
dependencies only.

---

**📍 Session 2 task (coding).** An AI assistant generated this:

```python
def apply_discount(price, percent):
    """Return price after a percent discount (0-100)."""
    return price - price * percent / 10
```

What test would expose the mistake?

**Answer:** `assert apply_discount(100, 10) == 90`. It returns 0, because
it divides by 10 instead of 100. Also test the edges: 0% → 100 and
100% → 0. Never accept generated code without a test that pins the
expected behaviour.

---

## Boss fight

An insurance customer wants a phone-based claims assistant. Callers describe
an accident and upload photos of the car damage. The assistant should open a
claim with the key details. Their dev team also wants to use coding agents to
build it faster.

**Your plan:**
- **Voice:** start with a cascaded pipeline (streaming ASR → LLM → streaming
  TTS) for inspectability and logging, with a latency budget under ~1 s to
  first audio, barge-in handling, and escalation to a human.
- **Photos:** a vision model extracts damage descriptions into a structured
  schema with "unknown" options. A human adjuster reviews before any payout
  decision.
- **Claim creation:** a tool call with a validated schema; the caller confirms
  the details read back to them.
- **Evaluation:** WER on real (consented) call recordings with accents and
  noise, field-level accuracy for claim extraction, a human review sample of
  damage assessments, and an end-to-end task success rate.
- **Safety and privacy:** consent notice for recording, PII redaction in logs,
  no voice cloning, fraud-awareness rules (no automatic payouts).
- **Coding agents:** use them with a spec, AGENTS.md conventions, tests and CI,
  small reviewed PRs, sandboxed permissions, verified dependencies, and
  security review of auth and data handling. Vibe coding only for throwaway
  prototypes.

---

## Interview practice (answer out loud)

**Q1. How does a multimodal LLM process an image?**

**Model answer:** "The image is split into patches, and a vision encoder
turns each patch into a vector. Those vectors are fed into the language model
alongside text tokens, so the model attends over both. Practically, images
consume tokens in proportion to their resolution, so cost and latency scale
with image size. Tiny text can become unreadable if the image is downscaled,
so I crop to relevant regions and validate extracted data."

**Q2. How would you evaluate a speech-to-text component?**

**Model answer:** "Word error rate on a labelled set of our real audio:
substitutions, deletions and insertions divided by the reference word count.
I'd slice it by accent, noise level and domain vocabulary, measure
diarization accuracy if speakers matter, and measure latency for streaming
use. I'd also check for hallucinated text in silent segments, and use custom
vocabulary for names and jargon."

**Q3. Cascaded vs native speech-to-speech voice agents?**

**Model answer:** "Cascaded is ASR, then the LLM, then TTS. It's modular, lets
me choose the best component for each step, and gives text logs for
debugging and evals, but every hop adds latency and tone is lost. Native
real-time models take audio in and produce audio out, with lower latency and
more natural turn-taking, but less control and inspectability. I'd pick based
on the latency target, the need for auditing, and how much control over each
step matters, and stream every stage either way."

**Q4. What is vibe coding, and when is it appropriate?**

**Model answer:** "It's Karpathy's term for building software by prompting
and accepting AI-generated code without really reading it. It's fine for
prototypes, personal tools and exploration. For production it's risky:
security holes, hallucinated or malicious dependencies, unmaintainable code.
There I'd use AI-assisted engineering with specs, small reviewed diffs,
tests and CI, least-privilege agent permissions, dependency verification, and
human accountability for merges."

**Q5. How do coding agents like Claude Code or Codex work under the hood?**

**Model answer:** "They're a model in a harness loop. The agent reads project
instruction files and explores the repository with search and file tools,
plans, edits files, runs commands like tests and linters, reads the output,
and iterates until the task is done or a limit is hit. Permissions control
which commands and edits need approval, sandboxes contain risk, and MCP
servers or sub-agents extend it. Tests are crucial because they give the
agent objective feedback."

**Q6. What concerns come with AI image generation in a product?**

**Model answer:** "Safety policies on harmful content, real-person likeness
and copyrighted material, enforced with moderation on prompts and outputs.
Provenance, via C2PA content credentials and watermarking, and labelling
AI-generated content where regulations require it. Plus cost and latency,
handled with caching and drafts, and evaluation through human preference and
prompt-adherence checks."
