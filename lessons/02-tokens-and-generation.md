---
id: 02-tokens-and-generation
group: 3
title: "Tokens and generation"
status: draft
reviewed: 2026-12-13
sources:
  - name: Andrej Karpathy, "Let's build the GPT Tokenizer" (video) and minbpe repo
    url: https://github.com/karpathy/minbpe
    version: repo checked 2026-12-05
  - name: OpenAI tiktoken (tokenizer library)
    url: https://github.com/openai/tiktoken
    version: checked 2026-12
  - name: Hugging Face LLM Course, chapter 6 (tokenizers) and chapter 1 (how transformers work)
    url: https://huggingface.co/learn/llm-course/chapter6/1
    version: checked 2026-12
  - name: Anthropic docs, Messages API, streaming, and token counting
    url: https://docs.anthropic.com/en/api/messages
    version: checked 2026-12
  - name: Holtzman et al., "The Curious Case of Neural Text Degeneration" (nucleus/top-p sampling)
    url: https://arxiv.org/abs/1904.09751
    version: ICLR 2020
  - name: Anthropic, "Effective context engineering for AI agents" (context rot)
    url: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
    version: 2025
  - name: Anthropic docs, sampling parameters (Messages API; model deprecations; API version 2026-10-21)
    url: https://platform.claude.com/docs/en/about-claude/model-deprecations
    version: checked 2026-12-13
  - name: Google, Gemini 3 developer guide (temperature 1.0 recommendation)
    url: https://ai.google.dev/gemini-api/docs/gemini-3
    version: checked 2026-12-13
  - name: Gemma 3 technical report (SentencePiece tokenizer, 262K vocabulary)
    url: https://arxiv.org/abs/2503.19786
    version: 2025
  - name: OpenAI developer community, GPT-5 temperature reports (non-official; re-check the OpenAI API reference)
    url: https://community.openai.com/t/temperature-in-gpt-5-models/1337133
    version: checked 2026-12-13
---

# Lesson 02: Tokens and generation

You don't need to open any link above. This lesson is the whole lesson.
It follows one sentence all the way through an LLM and back out again, then
covers the settings and limits every AI engineer must know: context windows,
temperature, top-k, top-p, streaming, latency and cost.

**Short on time (10 minutes)?** Read ideas 1 and 5, then close the lesson and explain out loud the whole loop from your prompt to the last token, including the reasons generation stops.

## Guide for NotebookLM (how to use this source)

Follow the course rules in source 00. For this lesson:
- **The core story is one pipeline.** Always draw it as a left-to-right
  diagram: text → tokens → token IDs → embeddings → model → scores (logits)
  → probabilities → pick one token → decode → append → repeat.
- **Video plan (8–12 min):** a hook ("Why does an LLM sometimes fail to count
  the r's in strawberry?"), then ideas 1–10 in order. Animate the loop of
  idea 5 (one token at a time). Show the probability bar chart changing as
  temperature goes from 0.2 to 1.5 (idea 6). End with interview question Q1.
- **Quiz focus:** scenario questions on choosing temperature/top-p, budgeting
  context windows, estimating cost, and explaining latency. Include the code
  snippets ("what does this code print / do?").
- **Debate idea:** "Long context window vs retrieval: which should we rely
  on?" (decision rule in idea 8).
- **Customize text for Video:** *"Teach only lesson 02. Draw the token
  pipeline as one diagram and reuse it. Show the temperature bar chart. One
  idea at a time. End with an interview recap."*

---

## 1. The big picture: an LLM is a next-token predictor

**Plain English.** An LLM does one thing over and over: given all the text so
far, it guesses **what comes next**, one small piece at a time. Each piece is
a **token**. A whole answer is just that guess repeated hundreds of times,
each new token added to the end before the next guess.

**The pipeline you'll learn in this lesson:**

```
"The cat sat"                     (text)
   → ["The", " cat", " sat"]      (tokens)
   → [976, 9059, 10139]           (token IDs: real o200k_base numbers)
   → [[0.12, -0.4, ...], ...]     (embeddings: a vector per token)
   → transformer model            (lots of layers of maths)
   → scores for every token in the vocabulary (logits)
   → probabilities (softmax)      " on": 62%, " down": 21%, ...
   → pick one token               " on"
   → decode back to text          "The cat sat on"
   → repeat with the longer text
```

**Key words**
- **Token:** a chunk of text the model works with: a word, part of a word,
  a space plus a word, a punctuation mark, or a byte.
- **Vocabulary:** the fixed list of all tokens a model knows (often 50,000 to
  200,000+).
- **Autoregressive:** generating one token at a time, each based on all the
  previous ones.

**Check yourself.** Does an LLM write a whole sentence at once and then show it?

**Answer:** No. It produces one token at a time, appending each to the text
before predicting the next. Streaming (idea 9) simply shows you those tokens
as they arrive.

---

## 1b. So how does ChatGPT or Claude "find" the answer to "Who are you?"

**Plain English.** It doesn't look anything up. There is **no database of
answers** inside the model. When you ask a question, three things happen:

1. **The app builds the input.** The chat app adds a hidden **system prompt**
   (for example "You are Claude, made by Anthropic…"), your past messages,
   and your new question. Everything becomes one long token sequence.
2. **The model predicts token after token.** Its **weights** (billions of
   numbers learned during training) turn that sequence into probabilities
   for the next token, again and again. "Who are you?" gets answered well
   because training (and the system prompt) made tokens like "I'm Claude…"
   very likely after that question.
3. **Optional tools add fresh facts.** If the app has **web search, file
   reading or retrieval (RAG)**, it fetches text first and pastes it into
   the input. The model then predicts the answer *from that text*. Without
   tools, the model only "knows" patterns from its training data, up to its
   **knowledge cutoff** date.

| Where the answer comes from | Example | Can it be outdated or wrong? |
|---|---|---|
| Patterns learned in training (weights) | "What is the capital of France?" | Yes: frozen at the knowledge cutoff, and it can **hallucinate** (sound confident but be wrong) |
| The system prompt | "Who are you?" → "I'm Claude…" | Only if the prompt is wrong |
| Text a tool put into the context | "What's the weather today?" (web search) | Only if the retrieved text is wrong |

**What the model actually sees: one token stream.** The app converts the
roles (system, user, assistant) into **special tokens** using the model's
**chat template**. Here's Llama 3's published format, simplified:

```
<|begin_of_text|><|start_header_id|>system<|end_header_id|>
You are a helpful support assistant.<|eot_id|>
<|start_header_id|>user<|end_header_id|>
Who are you?<|eot_id|>
<|start_header_id|>assistant<|end_header_id|>
```

The model continues from the last line, predicting the answer tokens, and
stops when it predicts its end-of-turn token (`<|eot_id|>`). That's why
"stop reason = end of turn" exists. Each provider has its own template;
hosted APIs apply it for you, but if you self-host an open model, a
wrong template is a classic cause of garbage output.

**Reasoning models** add one step: they first generate **thinking tokens**
(working the problem out), then the answer. It's still next-token prediction,
just with more tokens spent before answering (lesson 09).

**Check yourself.** A chatbot without web search confidently states last
week's football score. What happened?

**Answer:** It predicted plausible-looking tokens from training patterns.
It had no way to know last week's result. That's a hallucination. The fix
is a search or retrieval tool (lessons 05 and 08), or answering "I don't
know".

---

## 2. Tokenization: splitting text into tokens

**Plain English.** A **tokenizer** is a separate program (not the neural
network) that chops text into tokens and gives each a number. Most modern
LLMs use a method called **byte-pair encoding (BPE)** or a close relative.

**How BPE is built (Karpathy's minbpe explains this step by step):**
1. Start with the raw bytes of lots of text. Every single byte is a token.
2. Find the pair of neighbouring tokens that appears most often (for example
   "t" + "h").
3. Merge that pair into a new token ("th") and add it to the vocabulary.
4. Repeat thousands of times. Common words become single tokens; rare words
   stay split into pieces.

Because it starts from bytes, BPE can represent *any* text, including emoji,
code and any language. Nothing is ever "unknown"; it is just split into more
pieces.

**Rules of thumb for English (approximate):**
- 1 token ≈ 4 characters ≈ ¾ of a word.
- 100 tokens ≈ 75 words. A page of text ≈ 500–700 tokens.

**Example (with a GPT-style tokenizer; exact splits vary by tokenizer):**
- "hello" → 1 token
- "tokenization" → may be 2 tokens: "token" + "ization"
- "Supercalifragilistic" → several tokens

**Key words**
- **Tokenizer:** the program that converts text ↔ token IDs.
- **BPE (byte-pair encoding):** builds a vocabulary by repeatedly merging the
  most frequent pair of tokens.
- **Token ID:** the integer for a token in the vocabulary.
- **Special tokens:** reserved tokens for structure, like "end of text" or
  the markers that separate system, user and assistant turns in a chat.

**Code: what does this do?**

```python
import tiktoken                                  # OpenAI's tokenizer library

enc = tiktoken.get_encoding("o200k_base")       # one specific tokenizer
ids = enc.encode("The cat sat on the mat.")
print(ids)                                      # a list of integers
print(len(ids))                                 # how many tokens
print([enc.decode([i]) for i in ids])           # each token as text
print(enc.decode(ids))                          # back to the original string
```

**Answer:** It loads one tokenizer, turns the sentence into token IDs, prints
how many tokens there are, shows the text of each token (you'd see pieces
like "The", " cat", " sat"), and decodes the IDs back into the same sentence.
Encoding and decoding round-trip exactly.

**Real output (verified with tiktoken, o200k_base, December 2026):**

```
ids    = [976, 9059, 10139, 402, 290, 2450, 13]
count  = 7
pieces = ['The', ' cat', ' sat', ' on', ' the', ' mat', '.']
decode = 'The cat sat on the mat.'
```

Notice that the space belongs to the *start* of the next token (" cat").

**Predict, then check.** "Tokenization is fun!" gives 5 tokens:
`['Token', 'ization', ' is', ' fun', '!']` = `[4421, 2860, 382, 2827, 0]`.
What happens if you (a) add a second space before "is", or (b) use a
lower-case "t"?

**Answer:** (a) 6 tokens. The extra space becomes its own token `' '` (220),
and `' is'` stays the same: `['Token', 'ization', ' ', ' is', ' fun', '!']`.
(b) still 5 tokens, but the first ID changes: `'token'` is 10346 instead of
`'Token'` 4421. Same meaning to you, different numbers to the model. That's
why whitespace and casing can change cost and behaviour.

**Check yourself.** Why can an LLM struggle to count the letters in
"strawberry"?

**Answer:** The model never sees letters. It sees tokens such as "str" +
"aw" + "berry" (the split depends on the tokenizer). Counting letters
requires information the tokens hide. This is a classic interview question
about tokenization.

---

## 2b. Tokenizer families, and which models use which

**Plain English.** All modern tokenizers split text into sub-word pieces.
They differ in **how they choose the pieces**.

| Algorithm | How it builds the vocabulary | How it splits new text | Used by (examples) |
|---|---|---|---|
| **Byte-level BPE** | Start from bytes and repeatedly **merge the most frequent pair** | Apply the learned merges in order | GPT-4o and GPT-5 family (`o200k_base`), Llama 3 (about 128K vocab) |
| **WordPiece** | Like BPE, but merges the pair that most **increases the likelihood** of the training data | Greedy longest match; word pieces marked with `##` | BERT and many older encoder models |
| **Unigram (SentencePiece)** | Start with a big vocabulary and **remove** pieces that matter least, keeping a probability for each piece | Choose the most probable split of the whole word | T5; Gemma 3 and Gemini use a SentencePiece tokenizer (Gemma 3: about 262K vocab) |
| **Claude's tokenizer** | Not published by Anthropic | n/a | Claude models. Count tokens with Anthropic's **token-counting API**, and re-measure after upgrading model generations |

**SentencePiece** is a *library* that can run BPE or Unigram. It treats the
space as a normal symbol (shown as `▁`), so it works for languages without
spaces, like Japanese or Thai.

**Why vocabulary size matters:**
- **Bigger vocabulary (200K+):** fewer tokens per sentence (cheaper and
  faster, and more text fits in the window), especially for non-English
  languages and code.
- **The cost of a bigger vocabulary:** a bigger embedding table and output
  layer, so more memory.
- That's partly why newer tokenizers (cl100k_base → o200k_base, Gemma's
  262K) grew: better efficiency across many languages.

**Interview line:** "Different model families use different tokenizers, so
token counts and costs don't transfer between providers. Always count with
the target model's own tokenizer or token-counting endpoint."

**Check yourself.** Why can't you use tiktoken to estimate Claude costs
exactly?

**Answer:** tiktoken implements OpenAI's tokenizers. Claude uses its own,
unpublished tokenizer, so counts differ. Use Anthropic's token-counting
endpoint, or the `usage` field returned with each response.

---

## 3. Why the same text can be a different number of tokens

**Plain English.** Token counts depend on **which tokenizer**, **which
language** and even **spaces and capitals**.

1. **Spaces are usually part of the token.** "cat" and " cat" (with a
   leading space) are often *different* tokens. That is why prompts with odd
   spacing can behave slightly differently.
2. **Capitals and formatting matter.** "Hello", "hello" and "HELLO" can
   tokenize differently.
3. **Language matters.** Tokenizers are trained mostly on English-heavy data,
   so many other languages (for example Hindi, Thai, Japanese or Arabic) take
   **more tokens for the same meaning**. That means higher cost, more of the
   context window used, and sometimes slower output for those users.
4. **Numbers split unpredictably.** "1234567" might become "123" + "456" +
   "7", which is one reason LLMs can be unreliable at arithmetic.
5. **Different models, different tokenizers.** The same paragraph might be
   100 tokens for one model and 120 for another. **Never assume token counts
   transfer between providers.** Use that provider's token counter.

**Example.** A product supports English and Hindi users. The Hindi prompts
cost noticeably more per request because the same message takes more tokens.
An AI engineer should measure token counts per language when estimating cost.

**Check yourself.** Your app's cost estimate used one provider's tokenizer,
but you deploy on a different provider. What could go wrong?

**Answer:** The token counts (and therefore cost and context-window usage)
can differ, sometimes by 10–30% or more. Re-measure with the deployed
model's own token-counting tool.

---

## Quick refresher: probability in 60 seconds

- A **probability** is a number from 0 to 1 (0% to 100%) saying how likely
  something is.
- A **probability distribution** lists every possible outcome with its
  probability, and they **add up to 1**. Example for the next token after
  "The cat sat on the": mat 0.60, sofa 0.25, floor 0.10, everything else 0.05.
- **Sampling** = picking an outcome at random, *weighted* by those numbers.
  "mat" wins about 6 times in 10, but not always.
- **Greedy** = always picking the most likely one ("mat" every time).

That's all the maths you need for the rest of this lesson. Lesson 12 goes
deeper.

---

## 4. From token IDs to probabilities

**Plain English.** Inside the model:
1. Each token ID is looked up in an **embedding table** and turned into a
   vector (a list of numbers that captures meaning; lesson 04 goes deeper).
2. The vectors flow through many **transformer layers**. Each layer uses
   **attention** to let every token look at the earlier tokens and decide what
   matters (lesson 12 explains attention).
3. At the end, the model outputs one **score** for *every* token in the
   vocabulary. These raw scores are called **logits**.
4. **Softmax** turns logits into **probabilities** that add up to 100%.

```
Logits:         " on" 5.1   " down" 4.0   " quietly" 2.2   " banana" -3.0
After softmax:  " on" 70%   " down" 23%   " quietly" 4%    " banana" ~0%
```

**Same token, different meaning: how context gets in.** In o200k_base,
" bank" is token **6922** in both sentences (verified with tiktoken):
- "She deposited cash at the **bank**" → `[13684, 81460, 9342, 540, 290, 6922]`
- "She sat by the river **bank**" → `[13684, 10139, 656, 290, 20608, 6922]`

Same ID → the **same starting embedding**. But the transformer layers let
" bank" attend to the earlier tokens (" cash", " river"), so by the last
layer its **representation is different** in each sentence. Different
representations give different next-token scores (illustrative): after the money "bank",
" account" or " to" are likely; after the river "bank", " and" or " of"
are. *Then* sampling (idea 6) picks from those scores.

**Interview line:** "Token IDs and their starting embeddings are fixed.
Context enters through attention, which builds a context-dependent
representation at every position, and the next-token scores come from that."

**Key words**
- **Logits:** raw scores for each possible next token (higher = more likely).
- **Softmax:** a formula that turns scores into probabilities that sum to 1.
- **Forward pass:** one run of the input through the model's layers.

**Check yourself.** Does the model output a single word or a score for
every token in its vocabulary?

**Answer:** A score for every token in the vocabulary, turned into a
probability distribution. Choosing one token from it is a separate step
called **decoding** or **sampling** (idea 6).

---

## 5. The generation loop

**Plain English.** Generation is a loop:

```
text = prompt
repeat:
    probs = model(text)               # probabilities for the next token
    token = choose(probs)             # greedy or sampling (idea 6)
    if token is a stop token or limit reached: stop
    text = text + token
```

The loop stops when:
- the model produces an **end-of-turn / stop token**,
- it hits **max output tokens** (`max_tokens`),
- it produces one of your **stop sequences** (custom strings that end
  generation),
- or, in tool use, it asks to call a tool (lesson 03).

APIs report *why* generation stopped (for example Anthropic's `stop_reason`
can be `end_turn`, `max_tokens`, `stop_sequence` or `tool_use`). **Always check
it.** A `max_tokens` stop means the answer was cut off.

**Two phases (important for latency):**
- **Prefill:** the model reads your whole prompt at once (in parallel). This
  is fairly fast per token.
- **Decode:** it generates output one token at a time (sequential). This is
  the slow part.

The **KV cache** stores the model's intermediate results for tokens it has
already processed, so each new token doesn't recompute everything from
scratch. That is why the decode step is affordable. Prompt caching (lesson
03) reuses this idea across requests.

**Check yourself.** A user complains answers end mid-sentence. What's the
first thing you check?

**Answer:** The stop reason. If it's `max_tokens`, the output limit is too
low for the task. Raise `max_tokens`, or ask for shorter answers.

---

## 6. Choosing the next token: greedy, temperature, top-k, top-p

**Plain English.** Once you have probabilities, you must pick one token.

- **Greedy decoding:** always pick the most likely token. Predictable, but can
  be repetitive and dull for creative text.
- **Sampling:** pick randomly, *weighted* by the probabilities. More varied.

The settings below shape that random choice:

**Temperature.** Divides the logits before softmax.
- **Low (0–0.3):** sharpens the distribution. The top token dominates, so
  output is focused and consistent. Good for extraction, classification,
  code and factual Q&A.
- **Around 0.7–1.0:** balanced and natural.
- **High (>1):** flattens the distribution. Unlikely tokens get picked more,
  so output is creative but can become incoherent.

```
                 temp 0.2        temp 1.0        temp 1.5
" on"            ~99%            70%             52%
" down"          ~1%             23%             30%
" quietly"       ~0%             4%              11%
" banana"        ~0%             ~0%             ~2%
```

**Top-k.** Only consider the **k most likely** tokens (for example k = 40),
then sample among them. Cuts off the long tail of nonsense.

**Top-p (nucleus sampling).** Keep the **smallest set of tokens whose
probabilities add up to p** (for example p = 0.9), then sample among them.
Adapts automatically: when the model is confident, only a few tokens are
kept; when it is unsure, more are kept. (Holtzman et al. introduced this to
avoid both dull and degenerate text.)

**What are the defaults? (Checked December 2026. These change, so re-check
before an interview.)**

| Provider / model | Default temperature | Can you change it? |
|---|---|---|
| **Claude (Opus 4.7 and later, all Claude 5 models)** | Fixed by Anthropic | **No.** Non-default `temperature`, `top_p` or `top_k` returns an error, and API version 2026-10-21 removes them entirely. You steer behaviour with prompts and the **effort** setting instead |
| **Older Claude models (via older API versions)** | 1.0 (range 0–1) | Yes |
| **OpenAI GPT-5 reasoning models** | 1 | Reported as **not changeable** (only the default 1 is accepted); you control reasoning effort instead |
| **OpenAI non-reasoning chat models (for example GPT-4o, GPT-4.1)** | 1 (range 0–2) | Yes |
| **Google Gemini 3** | 1.0 | Allowed, but Google **strongly recommends keeping 1.0**: lower values can cause looping or worse reasoning |
| **Consumer apps (ChatGPT, claude.ai, Gemini app)** | Not published | **No**, users can't set it. The company picks settings per model |
| **Open-weight models you host (Llama, Qwen, Mistral)** | Set by you or the serving tool (model cards often recommend 0.6–0.8) | Yes, fully |

**Why the trend toward "don't touch temperature"?** Modern **reasoning
models** are trained and tuned to think at their default sampling settings.
Lowering the temperature can make their long chains of thought loop or get
worse. So providers moved control to **reasoning effort** and **prompting**.
Temperature still matters for older and open models, and it's a classic
interview question, so know what it does.

**"What temperature are you using right now?"** A chat assistant can't see
its own sampling settings. They're applied by the serving system *outside*
the model. For current Claude models it's Anthropic's fixed default.

**Check yourself.** Your team's old code sets `temperature=0` for
extraction, and it fails after upgrading to a newer Claude model. Why, and
what now?

**Answer:** Newer Claude models reject non-default sampling parameters.
Remove them, and get consistency from a strict prompt, **structured outputs**
(a JSON schema) and validation (lesson 03) instead of temperature.

**Work it out: one sampling decision.** The model's next-token
probabilities are: " mat" 55%, " sofa" 25%, " floor" 15%, " roof" 5%.
- With **top-k = 3**, which tokens can be picked?
- With **top-p = 0.75**, which tokens can be picked?
- Can either setting tell you *exactly* which token will appear?

**Answer:**
- **Top-k = 3:** mat, sofa and floor. The 3 most likely stay; roof is cut.
- **Top-p = 0.75:** mat and sofa. Add the probabilities from the top until
  you reach 0.75: 55% is not enough, and 55% + 25% = 80% is. Floor and roof
  are cut.
- **No.** Both only decide *which tokens are eligible*. Sampling then picks
  randomly among them, weighted by their probabilities (renormalised:
  with top-p here, mat ≈ 69% and sofa ≈ 31%). Only greedy decoding (always
  take the top token) is predictable.

**Repetition controls.** **Frequency penalty** reduces a token's score more
the more often it has already appeared. **Presence penalty** reduces it once
it has appeared at all. **Repetition penalty** is a similar setting in open
models. They help with loops like "the the the" or repeated phrases. Not all
providers offer all of them.

**Practical rules**
- Usually tune **either temperature or top-p, not both** (many providers
  recommend this).
- **Temperature 0 is not a guarantee of identical outputs.** Tiny numeric
  differences on GPUs and batching on the server can still change a token
  occasionally. For true reproducibility, store outputs, and design tests
  that don't depend on exact wording.
- Some reasoning models fix or ignore sampling settings. Check the provider's
  docs for each model.

**Code: what does this do?**

```python
import numpy as np

def sample(logits, temperature=1.0, top_p=1.0, rng=np.random.default_rng(0)):
    z = np.array(logits) / max(temperature, 1e-6)    # temperature scaling
    probs = np.exp(z - z.max()); probs /= probs.sum()  # softmax
    order = np.argsort(probs)[::-1]                    # most likely first
    cum = np.cumsum(probs[order])
    keep = order[: np.searchsorted(cum, top_p) + 1]    # nucleus (top-p)
    p = probs[keep] / probs[keep].sum()                # renormalise
    return rng.choice(keep, p=p)
```

**Answer:** It implements one decoding step. It scales logits by
temperature, converts them to probabilities with softmax, keeps only the
smallest group of top tokens whose probabilities add up to `top_p`,
renormalises, and randomly picks one token index. With `temperature` near
0 it almost always returns the top token (close to greedy). `z - z.max()`
keeps the exponentials numerically stable.

**Check yourself.** You're extracting invoice fields into JSON. Which
temperature?

**Answer:** Low (0–0.2). You want the most likely, consistent output, not
creativity. Also use structured output (lesson 03) and validate the JSON.

---

## 7. Decoding back to text

**Plain English.** The chosen token ID is turned back into text using the
same tokenizer, then appended. Because tokens can be pieces of words, or even
partial bytes of an emoji or non-English character, text is sometimes only
"complete" after a few tokens. That's why streaming UIs occasionally show a
broken character for a split second.

**Check yourself.** Why must you decode with the *same* tokenizer the model
uses?

**Answer:** Token IDs only have meaning in that tokenizer's vocabulary. ID
8415 might be " cat" in one tokenizer and something unrelated in another.

---

## 8. Context windows and token budgets

**Plain English.** The **context window** is the maximum number of tokens the
model can handle in one request: **input + output together**. Think of it as
a desk. Everything the model "sees" for this request must fit on the desk:
system prompt, conversation history, retrieved documents, tool definitions,
tool results, *and* the answer it writes. In 2026, frontier models commonly
offer hundreds of thousands of tokens, and some offer a million or more.

**Budgeting example.** Window: 200,000 tokens. You plan:
- System prompt + tool definitions: 3,000
- Conversation history: 20,000
- Retrieved documents: 30,000
- Reserved for the answer (`max_tokens`): 4,000
- Total: 57,000, which fits comfortably.

If history keeps growing, you must **trim, summarise or drop** older turns
(lesson 07 calls this compaction).

**Bigger isn't automatically better:**
- **Cost and latency** grow with every input token, on every request.
- **Context rot:** Anthropic and others observe that as context grows, the
  model gets worse at finding and using specific details. Information buried
  in the middle of a huge prompt is easier to miss.
- So the goal is "the smallest set of high-signal tokens", not "stuff
  everything in".

**Decision rule: long context vs retrieval**
- Use **long context** when the material is small enough, needed as a whole
  (for example one contract to review), and used for one task.
- Use **retrieval (RAG)** when the material is large, changes often, is
  shared across many requests, or only a small part is relevant to each
  question.

**Key words**
- **Context window:** max tokens per request, input + output.
- **Max output tokens:** the cap on the answer length for one request.
- **Truncation:** cutting text to fit; done carelessly it silently drops
  important information.

**Check yourself.** A 1,000-page manual fits in a 1M-token window. Should you
paste it into every request of your support bot?

**Answer:** Usually no. It's expensive and slow on every call, and accuracy
can drop with very long context. Retrieve the few relevant sections instead
(lesson 05). Use the full manual only for rare, whole-document tasks.

---

## 9. Streaming and latency

**Plain English.** **Streaming** means the API sends tokens to your app as
they're generated, instead of waiting for the whole answer. The total time
is about the same, but the user sees the response begin almost instantly, so
it *feels* much faster.

**Latency vocabulary (interviewers love these):**
- **TTFT (time to first token):** how long until the first token arrives.
  Driven by network time, queueing, and **prefill** (prompt length).
- **Output speed (tokens per second):** how fast tokens arrive after that.
  Driven by **decode** speed, model size and server load.
- **Total latency ≈ TTFT + (output tokens ÷ tokens per second).**

**Example.** TTFT 0.6 s, 60 tokens/s, 600-token answer:
0.6 + 600/60 = **10.6 seconds** total. Streaming shows text at 0.6 s.
Without streaming, the user stares at a spinner for 10.6 s.

**How to reduce latency:**
- Shorter prompts (faster prefill) and **prompt caching** for repeated
  prefixes.
- **Shorter outputs**: ask for concise answers and set `max_tokens`. Output
  tokens are the slow part.
- **Smaller or faster models** for simple steps.
- Run independent calls **in parallel**.
- **Stream** for any user-facing text.

**Code: what does this do?**

```python
import anthropic

client = anthropic.Anthropic()        # reads ANTHROPIC_API_KEY from the environment

with client.messages.stream(
    model="claude-sonnet-5-5",
    max_tokens=500,
    messages=[{"role": "user", "content": "Explain tokens in 3 sentences."}],
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)   # show each chunk immediately
    final = stream.get_final_message()

print("\n", final.usage.input_tokens, final.usage.output_tokens, final.stop_reason)
```

**Answer:** It sends one request with streaming on, prints each text chunk
as soon as it arrives (so the user sees the answer being typed), then reads
the final message to print how many input and output tokens were used and
why generation stopped. The API key comes from an environment variable, not
from the code.

**Check yourself.** Users say your chatbot "feels slow", but the total
generation time is fine. What's the cheapest fix?

**Answer:** Turn on streaming so text appears within the TTFT. Then check
whether TTFT itself is high: is the prompt huge, or is the cache missing?

---

## 10. Cost: how you pay for tokens

**Plain English.** Hosted LLM APIs charge **per token**, usually quoted per
million tokens, with **separate prices for input and output**. Output tokens
usually cost several times more than input tokens.

**Formula:**
`cost per request = input_tokens × input_price + output_tokens × output_price`

**Example (illustrative prices, not any real model):** input $3 per million
tokens, output $15 per million.
- Request: 2,000 input tokens, 500 output tokens.
- Input: 2,000 × $3 / 1,000,000 = $0.006
- Output: 500 × $15 / 1,000,000 = $0.0075
- **Total ≈ $0.0135 per request.** At 100,000 requests/day ≈ **$1,350/day**.

**What drives cost up (and how to fix it):**
- **Long system prompts or documents re-sent every time** → prompt caching
  (cached input is billed at a big discount) and retrieval instead of
  stuffing.
- **Growing chat history** → trim or summarise.
- **Verbose outputs** → ask for concise formats and cap `max_tokens`.
- **Reasoning ("thinking") tokens** → many reasoning models generate hidden
  or visible thinking tokens that are **billed as output**. Set a thinking
  budget or effort level, and use reasoning only where it pays off.
- **Using the biggest model for everything** → route simple tasks to smaller,
  cheaper models (lesson 09).
- **Batch APIs** → many providers offer large discounts for non-urgent jobs
  processed asynchronously.

**Key words**
- **Input tokens / output tokens:** billed separately; output costs more.
- **Usage object:** the part of an API response that reports token counts.
  Log it on every call.
- **Reasoning tokens:** tokens a reasoning model generates while "thinking";
  usually billed as output.

**Check yourself.** Your monthly bill doubled after you added a 6,000-token
policy document to the system prompt. Name two fixes.

**Answer:** (1) Prompt caching for that fixed prefix, so repeated reads are
billed at a discount. (2) Retrieve only the relevant policy sections per
question instead of the whole document. Also check that it isn't duplicated
in history.

---

## Boss fight

A customer's multilingual support bot (English and Japanese) is slow and
expensive, and sometimes cuts off answers. Their setup: a 15,000-token
system prompt with the full FAQ, the full chat history sent every turn,
temperature 1.2, `max_tokens` 300, no streaming.

**Your diagnosis and plan:**
- **Cut-off answers:** `max_tokens` 300 is too low, especially for Japanese,
  which uses more tokens. Check `stop_reason`, then raise the limit and ask
  for concise answers.
- **Slow:** no streaming (poor perceived speed) and a huge prompt (slow
  prefill / high TTFT). Turn on streaming. Cache the static system prompt.
  Retrieve only the relevant FAQ entries.
- **Expensive:** 15k tokens plus the growing history are re-sent every turn.
  Use caching and retrieval, and summarise older turns.
- **Quality:** temperature 1.2 is too random for support. If the model
  allows it, use about 0.2–0.5. On newer models that fix sampling (for
  example Claude 5), remove the setting and get consistency from a tighter
  prompt, structured output and validation instead.
- **Measure:** log input and output tokens per language, TTFT, and stop
  reasons, before and after the changes.

---

## Interview practice (answer out loud)

**Q1. Walk me through what happens from the moment I send a prompt to an LLM
until I see the answer.**

**Model answer:** "The text is tokenized into token IDs using the model's
tokenizer, usually a BPE variant. Each ID is mapped to an embedding vector,
and the sequence goes through the transformer layers, where attention lets
each position use the earlier context. The final layer produces logits, a
score for every token in the vocabulary, and softmax turns them into
probabilities. A decoding strategy picks one token: greedy, or sampling
shaped by temperature, top-k and top-p. That token is decoded to text,
appended, and the loop repeats until a stop token, a stop sequence or the
max-tokens limit. With streaming, each token is sent to the client as it's
generated. The first phase, reading the prompt, is called prefill, and the
token-by-token phase is decode, which dominates latency for long answers."

**Q2. What are temperature and top-p, and how would you set them for (a) data
extraction and (b) brainstorming?**

**Model answer:** "Temperature rescales the logits before softmax. Low
temperature sharpens the distribution toward the top token, and high
temperature flattens it. Top-p, or nucleus sampling, keeps only the smallest
set of tokens whose cumulative probability reaches p, then samples from
those. For extraction I'd use low temperature, around 0 to 0.2, plus
structured outputs and validation, because I want consistency. For
brainstorming I'd go higher, around 0.8 to 1, for variety. I'd tune one of
the two settings, not both, and remember that even temperature 0 isn't
perfectly deterministic on real infrastructure."

**Q3. Why might the same prompt cost more in one language than another?**

**Model answer:** "Tokenizers are trained mostly on English-heavy data, so
English text compresses into fewer tokens. Many other languages need more
tokens for the same meaning. Since pricing, context usage and generation time
are all per token, those users cost more and wait longer. I'd measure token
counts per language with the provider's own tokenizer when estimating cost."

**Q4. The model supports a 1M-token context. Why not put all our documents in
every prompt?**

**Model answer:** "Cost and latency scale with input tokens on every call, so
it would be slow and expensive. Quality can also degrade with very long
contexts. Models are worse at using details buried in huge prompts, which is
sometimes called context rot. Retrieval gives the model a small, relevant,
high-signal context, and it updates instantly when documents change. I'd
reserve long context for whole-document tasks like reviewing one long
contract."

**Q5. How do you reduce LLM latency in a user-facing app?**

**Model answer:** "First I'd measure TTFT and tokens per second separately.
For TTFT: shorter prompts, prompt caching for static prefixes, a closer
region or faster model. For generation time: fewer output tokens through
concise formats and a sensible max-tokens. Use smaller models for simple
steps and parallelize independent calls. And always stream user-facing text,
because perceived latency is mostly about time to first token."

**Q6 (code). This agent's answers are cut off sometimes. Here's the response
handling: `print(resp.content[0].text)`. What's missing?**

**Model answer:** "It never checks `stop_reason`. If it's `max_tokens`, the
output was truncated, and we should raise the limit, ask for shorter output
or continue the generation. If it's `tool_use`, the first content block may
not even be text. I'd branch on `stop_reason` and log token usage."
