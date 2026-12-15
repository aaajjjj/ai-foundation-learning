# Lesson 02: Tokens and generation. Video and chat prompts

Tick **only "02 – Tokens and generation"** as the source. Don't add this
document to the notebook; just copy from it.

- **Videos:** Studio → Video Overview → Customize. Format: **Explainer**. Paste
  **one** part per video. Lesson 02 is the biggest lesson, so it has 4 parts. Let NotebookLM choose the length.
- **Chat:** use the general chat prompts (see the end of this doc). Chat has no
  length limit, so use it to go deeper and to ask the "but why?" questions a video skips.

---

## VIDEO 1 of 4: How an LLM produces an answer (ideas 1, 1b, 2)

```
This video covers ONLY these parts of lesson 02: idea 1 (an LLM is a next-token predictor), idea 1b (how ChatGPT or Claude "finds" an answer: no lookup, the system prompt, weights, tools, knowledge cutoff, reasoning models) and idea 2 (tokenization and BPE). Ignore everything else. This is a complete, standalone video: never mention other parts, other videos, or "next time".

Audience: a software engineer, new to AI, preparing for AI engineer and FDE interviews.

Open with this hook: "You type 'Who are you?' and an answer appears word by word. Nothing was looked up. So where did it come from?"
Build the video around ONE complete generation step first: tokenize "The cat sat on the mat." (show the pieces and IDs), then give the model the unfinished phrase "The cat sat on the", show three possible next tokens with probabilities clearly labelled "illustrative" (for example mat 60%, sofa 25%, floor 10%, all other tokens 5%, so the total is 100%), pick one, append it, and repeat. Save the probability maths for another video. Everything else in this video attaches to that picture.
If time is short, keep the generation step and idea 1b in full, and shorten idea 2's BPE walkthrough.

On-screen text (I watch without sound or captions):
- Every slide has a one-sentence headline that states what the narrator is saying.
- After every prediction question and interview question, SHOW the answer and its one-sentence reason as on-screen text, and keep the diagram or numbers visible while explaining. Never give an answer by voice only.
- Show these definitions as text, at the moment each is first used: token, token ID, tokenizer, autoregressive, system prompt, knowledge cutoff, hallucination, BPE. Other terms get a one-line plain meaning only.
- Show the lesson's table "Where the answer comes from" as a table.
- Show the real tokenizer output exactly: "The cat sat on the mat." → [976, 9059, 10139, 402, 290, 2450, 13], 7 tokens.
- Use labelled diagrams, not decorative pictures.

Teach:
- Idea 1: the generation step above, then the lesson's full pipeline diagram as a summary. For embeddings, logits and softmax, give a one-line plain meaning only ("a list of numbers per token", "a score for every possible next token", "turns scores into percentages"); don't go deeper here.
- Idea 1b: trace "Who are you?" through the app → system prompt → model → answer. Show the lesson's Llama 3 chat-template example on screen: the roles become special tokens in ONE token stream, and the model stops when it predicts its end-of-turn token. Then a contrast: "What's the weather today?" with and without web search.
- Idea 2: show BPE merging pairs step by step, then the real IDs.
- Predict-first pause: "A chatbot without search states last week's football score. Where did it come from?" Then reveal the answer.

End with a recap slide (the 3 ideas, one line each), then this interview question, a pause, and a short spoken model answer: "Walk me through what happens from the moment I send a prompt to an LLM until I see the answer."
```

## VIDEO 2 of 4: Tokenizers and token counts (ideas 2b, 3)

```
This video covers ONLY ideas 2b (tokenizer families: byte-level BPE, WordPiece, Unigram/SentencePiece, Claude's unpublished tokenizer, and vocabulary size) and 3 (why the same text can be a different number of tokens) of lesson 02. Assume I know what a token is; recap it in one sentence. This is a complete, standalone video: never mention other parts or videos.

Audience: a software engineer, new to AI, preparing for AI engineer and FDE interviews.

Open with this hook: "Two customers ask the same question, one in English and one in Hindi. The Hindi one costs noticeably more. Why?"
If time is short, keep the 'Tokenization is fun!' example and the language cost example in full, and shorten the WordPiece and Unigram details.

On-screen text (I watch without sound or captions):
- Every slide has a one-sentence headline that states what the narrator is saying.
- After every prediction question and interview question, SHOW the answer and its one-sentence reason as on-screen text, and keep the diagram or numbers visible while explaining. Never give an answer by voice only.
- Show the lesson's tokenizer-families table as a table: algorithm, how it builds the vocabulary, how it splits text, which models use it.
- Show the "Tokenization is fun!" example: 5 tokens; with a double space, 6 tokens; lower-case "t" changes the first ID (4421 → 10346).

Teach:
- How BPE, WordPiece and Unigram differ, using one word split by each approach.
- Why a bigger vocabulary means fewer tokens but more memory.
- The 5 reasons token counts change (spaces, capitals, language, numbers, model), with the English vs Hindi cost example and the "strawberry" letter-counting example.
- Predict-first pause: "Can you use tiktoken to estimate Claude costs exactly?" Then reveal the answer.

End with a recap slide, then this interview question, a pause, and a short spoken model answer: "Why might the same prompt cost more in one language than another?"
```

## VIDEO 3 of 4: Picking the next token (probability refresher, ideas 4–7)

```
This video covers ONLY the "probability in 60 seconds" refresher and ideas 4 to 7 of lesson 02: logits and softmax (including the "same token, different meaning" bank example), the generation loop and its stop conditions, choosing the next token (greedy, temperature, top-k, top-p, repetition penalties, and the table of provider DEFAULT temperatures), and decoding. Recap tokens in one sentence only. This is a complete, standalone video: never mention other parts or videos.

Audience: a software engineer, new to AI, preparing for AI engineer and FDE interviews.

Open with this hook: "The model has a probability for every possible next token. How did it get those numbers, who decides which token it says, and can you control it?"
First, show where the scores come from using the lesson's "bank" example: " bank" is token 6922 in both "She deposited cash at the bank" and "She sat by the river bank", so it starts with the same embedding, but attention builds a different representation from the earlier words, which gives different next-token scores. Show both token-ID lists on screen.
Then give the MOST time to the lesson's "Work it out: one sampling decision" exercise (mat 55%, sofa 25%, floor 15%, roof 5%): ask which tokens survive top-k = 3 and top-p = 0.75, and whether either setting fixes the exact token. Pause, then reveal with the bars highlighted. Next most important: the generation loop and the temperature bar charts. Keep the defaults table short: show it, then explain the one trend (reasoning models fix temperature).

On-screen text (I watch without sound or captions):
- Every slide has a one-sentence headline that states what the narrator is saying.
- After every prediction question and interview question, SHOW the answer and its one-sentence reason as on-screen text, and keep the diagram or numbers visible while explaining. Never give an answer by voice only.
- Show each definition as text: probability distribution, logits, softmax, greedy, sampling, temperature, top-k, top-p, stop reason, reasoning effort.
- Show the lesson's temperature table (temp 0.2 / 1.0 / 1.5) as bar charts.
- Show the provider defaults table (Claude, OpenAI, Gemini, consumer apps, open models) as a table, with the date it was checked.

Teach:
- The generation loop as a labelled diagram, with its stop conditions.
- Why newer reasoning models fix temperature, and use effort and prompting instead.
- Predict-first pause: "Temperature 0: is the answer always correct?" Then reveal.
- "What changes if...": old code sets temperature=0, and after upgrading to a Claude 5 model (which rejects non-default sampling settings) every request errors. What do you do?

End with a recap slide, then this interview question, a pause, and a short spoken model answer: "What are temperature and top-p, and how do you get consistent output from a model that doesn't let you change them?"
```

## VIDEO 4 of 4: Running it in production (ideas 8–10 and the boss fight)

```
This video covers ONLY ideas 8, 9 and 10 of lesson 02 (context windows and token budgets, streaming and latency, cost) plus the lesson's Boss fight. Recap tokens and the generation loop in one sentence only. This is a complete, standalone video: never mention other parts or videos.

Audience: a software engineer, new to AI, preparing for AI engineer and FDE interviews.

Open with this hook: "A customer's AI support bot is slow, expensive and cuts answers off mid-sentence. Everything you need to fix it is in this video."
If time is short, keep the cost calculation and the Boss fight in full.

On-screen text (I watch without sound or captions):
- Every slide has a one-sentence headline that states what the narrator is saying.
- After every prediction question and interview question, SHOW the answer and its one-sentence reason as on-screen text, and keep the diagram or numbers visible while explaining. Never give an answer by voice only.
- Show each definition as text: context window, input budget, output budget, time to first token (TTFT), tokens per second, input vs output token price.
- Show every calculation from the lesson step by step, with the numbers written out.

Teach:
- The context window as a fixed-size desk shared by the system prompt, history, documents and the answer.
- Why streaming improves how fast it feels, but not the total time.
- A worked cost calculation, and why output tokens cost more.
- Predict-first pause: "The model supports 1M tokens. Why not send all our documents every time?" Then reveal.
- Boss fight as a real customer problem: pause on "what would you check first?", then the plan, decision by decision.

End with a recap slide, then this interview question, a pause, and a short spoken model answer: "How do you reduce LLM latency in a user-facing app?"
```

---

## CHAT PROMPTS

Use the general prompts in **"00 – Chat prompts (all lessons)"** in this folder. They
work for every lesson. For lesson 02, also paste this extra interview drill:

**Lesson 02 extra: two real customer scenarios**
```
Interview me on these two scenarios from this lesson, one at a time. Ask, stop and wait for my answer, score it 1–5 (accuracy, mechanism, application), then change one constraint and let me revise before showing the model answer.
(1) "Customer A waits five seconds before any text appears, then the answer arrives quickly. Customer B sees text immediately, but it trickles out slowly. What would you measure first for each?" (Expected: A = queueing, network and prefill / time to first token, driven by prompt length; B = output tokens per second and output length.) Follow up: "What does the KV cache let the model reuse while it generates the next token?"
(2) "Our replies started cutting off after we added more chat history. What would you inspect first, and what evidence would tell an output cap apart from a context-limit problem?"
```
