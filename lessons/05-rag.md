---
id: 05-rag
group: 7
title: "Retrieval-augmented generation (RAG)"
status: draft
reviewed: 2026-12-06
sources:
  - name: Lewis et al., "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks"
    url: https://arxiv.org/abs/2005.11401
    version: NeurIPS 2020
  - name: Anthropic, "Introducing Contextual Retrieval"
    url: https://www.anthropic.com/news/contextual-retrieval
    version: September 2024
  - name: DataTalksClub LLM Zoomcamp (2026 cohort materials)
    url: https://github.com/DataTalksClub/llm-zoomcamp
    version: 2026 folder, checked 2026-12-05
  - name: Liu et al., "Lost in the Middle: How Language Models Use Long Contexts"
    url: https://arxiv.org/abs/2307.03172
    version: TACL 2024
  - name: Microsoft, Generative AI for Beginners, lesson 15 (RAG and vector databases)
    url: https://github.com/microsoft/generative-ai-for-beginners
    version: main branch, checked 2026-12-05
  - name: NirDiamant/RAG_Techniques (reference catalogue of RAG techniques)
    url: https://github.com/NirDiamant/RAG_Techniques
    version: checked 2026-12-05
---

# Lesson 05: Retrieval-augmented generation (RAG)

You don't need to open any link above. This lesson is the whole lesson.
RAG is the **most common real-world LLM architecture** and the **most common
interview topic** for AI engineers and FDEs. We follow one document all the
way from a PDF to a cited answer, then learn to diagnose failures.

**Short on time (10 minutes)?** Read ideas 1–2, then close the lesson and explain out loud what happens when a document is added (the indexing pipeline), and what happens when a user asks a question (the query pipeline).

## Guide for NotebookLM (how to use this source)

Follow the course rules in source 00. For this lesson:
- **Video plan (10–12 min):** a hook ("The bot confidently quoted a refund
  policy that was replaced last month. Where did it go wrong?"). Draw the
  **two-pipeline diagram** from idea 2 (indexing offline, querying online)
  and reuse it, highlighting each stage as you teach ideas 3–9. Use idea 10's
  **diagnosis flowchart** as the climax.
- **Quiz focus:** chunking trade-offs, reranking, citations, and especially
  **"is this a retrieval failure or a generation failure?"** scenarios.
  Also RAG vs fine-tuning. Include the code snippets.
- **Debate idea:** "RAG vs fine-tuning for a company knowledge bot" (decision
  rule in idea 11).
- **Customize text for Video:** *"Teach only lesson 05. Draw the indexing and
  querying pipelines and highlight each stage as you go. Finish with the
  retrieval-vs-generation diagnosis flowchart and an interview recap."*

---

## 1. Why RAG exists

**Plain English.** An LLM only knows what was in its training data, frozen
at a cutoff date. It doesn't know your company's documents, today's prices,
or this customer's account. If you ask anyway, it may **hallucinate**: produce
a fluent, confident, wrong answer.

**RAG** fixes this by **retrieving** relevant passages from your own data at
question time and putting them into the prompt, so the model **generates** an
answer **grounded** in those passages, ideally with **citations**.

**Why it's popular:**
- **Fresh:** update a document, and answers change immediately, with no
  retraining.
- **Private:** your data stays in your systems and is sent only per request.
- **Traceable:** citations let users verify the answer.
- **Cheaper** than fine-tuning for knowledge, and access control can be
  enforced per user.

**Key words**
- **Hallucination:** confident but false or unsupported model output.
- **Grounding:** making the model base its answer on provided sources.
- **Knowledge base / corpus:** the collection of documents you retrieve from.

**Check yourself.** Why not just fine-tune the model on company documents
so it "knows" them?

**Answer:** Fine-tuning is poor at reliably storing changing facts. It is
slow and costly to update, hard to cite, and can't enforce per-user
permissions. RAG is better for knowledge. Fine-tuning is better for
behaviour and format (idea 11, lesson 13).

---

## 2. The two pipelines

```
INDEXING (offline; re-run when documents change)
 sources (PDF, HTML, Docs, tickets, DB rows)
   → load & parse → clean → chunk → (add context/metadata) → embed → store in index

QUERYING (online; every question)
 question → (rewrite query) → retrieve top-k (vector / hybrid + filters)
   → rerank → assemble context → LLM generates grounded answer with citations
   → (check / log / evaluate)
```

Every stage can fail. The skill is knowing **which stage** is responsible
when an answer is wrong (idea 10).

---

## 3. Loading and parsing: garbage in, garbage out

**Plain English.** Real customer data is messy: scanned PDFs, tables,
headers and footers, slides, wikis, emails. Parsing is often **the** hardest
part of enterprise RAG, and it's where FDE projects win or lose.

**Common problems and fixes:**
- **Scanned PDFs** have images, not text. Use **OCR** (optical character
  recognition), or a vision-capable model or document-parsing service.
- **Tables** turned into jumbled text lose their meaning. Use a parser that
  preserves table structure (for example converting it to Markdown), or
  describe tables in text.
- **Headers, footers and page numbers** repeat on every page and pollute
  chunks. Strip them.
- **Multi-column layouts** get read in the wrong order. Use layout-aware
  parsers.
- **Duplicates and outdated versions** cause conflicting answers. Dedupe, and
  keep a "current version" flag in metadata.

**Metadata to capture at load time:** source URL or path, title, section
headings, date and version, author, product or department, language, and
**access permissions** (who can see it).

**Check yourself.** Answers about pricing are nonsense, even though the
pricing PDF is in the index. Where do you look first?

**Answer:** At the parsed text of that PDF. Pricing is often in tables or
scanned images that parsed badly. Read what was actually stored before
blaming the model.

---

## 4. Chunking: cutting documents into retrievable pieces

**Plain English.** You can't embed a 200-page manual as one vector. It would
blur every topic together, and it might exceed the embedding model's input
limit. So you split documents into **chunks**, typically a few hundred to
around a thousand tokens each.

**Strategies:**
- **Fixed-size with overlap:** for example 500 tokens with 50 tokens of
  overlap, so a sentence cut at a boundary appears in both chunks. Simple
  baseline.
- **Recursive / structure-aware:** split on headings, then paragraphs, then
  sentences, keeping sections intact. Usually better for docs with structure.
- **Semantic chunking:** split where the topic changes (using embedding
  similarity between sentences).
- **Document-specific:** code split by function, chat logs by conversation,
  FAQs by question-answer pair.

**The trade-off:**
- **Chunks too small:** precise matches, but each chunk lacks context ("It
  costs $20": what costs $20?).
- **Chunks too large:** context is preserved, but the embedding blurs several
  topics, retrieval gets less precise, and you waste tokens in the prompt.

**Contextual retrieval (Anthropic, 2024).** Before embedding, prepend a short
LLM-generated note to each chunk explaining where it sits in the document
("This chunk is from Acme's 2026 refund policy, section on digital
goods…"). In Anthropic's experiments, contextual embeddings plus contextual
BM25 cut retrieval failures by about **49%**, and adding reranking brought it
to about **67%**.

**Code: what does this do?**

```python
def chunk(text, size=500, overlap=50):
    words = text.split()
    step = size - overlap
    return [" ".join(words[i:i + size]) for i in range(0, max(len(words) - overlap, 1), step)]
```

**Answer:** It splits text into chunks of about `size` words, where each new
chunk starts `size - overlap` words after the previous one, so neighbouring
chunks share 50 words. That overlap reduces the chance of an important
sentence being split across two chunks. It counts words, not tokens, which is
a simplification. Production code usually counts tokens, and respects
sentence and heading boundaries.

**Check yourself.** Retrieved chunks keep containing "See the table below"
but not the table. What's wrong?

**Answer:** Chunking split the text from its table. Use structure-aware
chunking that keeps a table with its heading and lead-in text, or add
context to each chunk.

---

## 5. Embedding, indexing and metadata

Covered in depth in lesson 04. The RAG-specific reminders:
- Use the **same embedding model** for chunks and queries.
- Store **chunk text + metadata + vector** together, so you can filter, cite
  and display the source.
- Plan **incremental re-indexing**: when a document changes, re-parse,
  re-chunk and re-embed only that document, and delete its old chunks.
  Stale chunks are a top cause of wrong answers.

**Check yourself.** A policy was updated, but the bot still quotes the old
version alongside the new one. Why?

**Answer:** The old chunks were never deleted when the new version was
indexed. Re-indexing must replace a document's chunks, not just add new
ones. Store document IDs and versions in metadata to make this easy.

---

## 6. Retrieval: getting the right chunks

**Plain English.** Retrieval returns the top-k chunks most relevant to the
question.

**Techniques that improve it:**
- **Hybrid search** (keyword + vector) is a strong default (lesson 04).
- **Metadata filters:** product, date, language. **Access-control filters are
  mandatory:** a user must never retrieve documents they can't see. Enforce
  this in code on every query.
- **Query rewriting:** turn a chatty follow-up ("what about for Canada?")
  into a standalone query ("refund policy for Canadian customers") using the
  conversation history. Essential in multi-turn chat.
- **Multi-query:** generate a few phrasings, retrieve for each, and merge.
- **HyDE (hypothetical document embeddings):** have the LLM write a
  hypothetical answer, then embed that to search. It sometimes matches
  documents better than a short question does.
- **Choosing k:** too few and you miss the answer; too many and you add noise
  and cost. A common pattern is to retrieve ~20–50 broadly, then rerank down
  to ~3–8.

**Check yourself.** In a chat, the second question "and how much is it?"
retrieves random chunks. Fix?

**Answer:** Query rewriting. Use the conversation history to turn it into a
standalone query ("how much does the Premium plan cost?") before
retrieving.

---

## 7. Reranking

**Plain English.** First-stage retrieval (embeddings) is fast but rough. It
compares a query vector and a chunk vector made *separately*. A **reranker**
(usually a **cross-encoder**) reads the **query and each candidate chunk
together** and scores how well that chunk answers the question. It's slower,
so you apply it only to the top 20–50 candidates, but it's much more
accurate, especially for intent and negation.

```
retrieve 50 candidates (fast, broad)  →  rerank (slow, precise)  →  keep top 5
```

**Key words**
- **Bi-encoder:** embeds the query and the document separately (normal
  embedding search). Fast, and the document side is precomputable.
- **Cross-encoder:** processes the query and document together. Accurate, but
  can't be precomputed, so it's slower.
- Examples: hosted rerank APIs (for example Cohere Rerank, Voyage rerankers)
  or open models (for example BGE rerankers).

**Check yourself.** The right chunk is usually in the top 30 but rarely in
the top 3. What do you add?

**Answer:** A reranker. The retriever has good recall but poor precision at
the top, which is exactly what reranking fixes.

---

## 8. Context assembly and grounded generation

**Plain English.** Now you build the prompt: instructions, retrieved chunks
(with IDs and sources), and the question.

**A good grounded-generation prompt:**

```
You answer questions about Acme's policies using ONLY the documents below.
- If the documents don't contain the answer, say "I couldn't find this in our
  policies" and suggest contacting support.
- Cite the document IDs you used in square brackets, e.g. [doc-3].
- If documents conflict, prefer the most recent and mention the conflict.

<documents>
<doc id="doc-1" title="Refund policy" updated="2026-11-02">...</doc>
<doc id="doc-2" title="Digital goods FAQ" updated="2025-04-10">...</doc>
</documents>

Question: Can I get a refund on an e-book after 20 days?
```

**Context assembly tips:**
- **Deduplicate** near-identical chunks.
- Keep within a **token budget** (lesson 02).
- **Order matters:** models can under-use information in the middle of long
  contexts ("lost in the middle", Liu et al.). Put the best chunks first, or
  first and last, and don't overstuff.
- Include **dates or versions** so the model can resolve conflicts.

**Check yourself.** Why tell the model what to do when the documents don't
contain the answer?

**Answer:** Otherwise it tends to fill the gap from its training data, or
invent something. An explicit "say you don't know" path is one of the most
effective hallucination controls.

---

## 9. Citations

**Plain English.** Citations make answers **verifiable** and build user
trust. Ask the model to cite the chunk IDs it used, then **render them as
links** to the source. Some APIs have built-in citation features that return
exact quoted spans.

**Verify citations:** check that each cited ID was actually in the context,
and, for higher stakes, that the cited text supports the claim. You can
automate this with a quick string match, or with an LLM-judge check (lesson
06).

**Check yourself.** The bot cites [doc-7], but only doc-1 to doc-5 were
provided. What does that tell you?

**Answer:** The citation is hallucinated. The answer may not be grounded. Add
code that validates citations against the provided IDs, and treat failures
as an eval signal.

---

## 10. Diagnosis: was it retrieval or generation?

**This is the #1 RAG interview skill.** When an answer is wrong, **look at
what was retrieved before blaming the model.**

```
Wrong answer
  │
  ├─ Was the correct information in the retrieved chunks?
  │     │
  │     ├─ NO → RETRIEVAL problem
  │     │        • is the info in the corpus at all? (ingestion/parsing gap)
  │     │        • stale or duplicate versions? (re-indexing)
  │     │        • bad chunking (answer split / buried)?
  │     │        • query mismatch (needs rewriting, hybrid, filters)?
  │     │        • ranked too low (add reranker, raise k)?
  │     │        • filtered out by mistake (metadata/permissions)?
  │     │
  │     └─ YES → GENERATION problem
  │              • model ignored context / used its own knowledge (prompt: "only from documents")
  │              • misread or mixed up chunks (too much noise; fewer, better chunks)
  │              • conflicting chunks (dates/versions, conflict rule)
  │              • reasoning error (stronger model / reasoning)
  │              • format or citation errors (structured output, validation)
```

**Metrics that separate the two (more in lesson 06):**
- **Retrieval:** **hit rate@k** (was *at least one* relevant chunk in the top
  k?), **recall@k** (what fraction of *all* the chunks the answer needs were in
  the top k?), **MRR**
  (how high was the first relevant chunk?), precision@k.
- **Example:** a question needs three passages (the general refund rule, the
  digital-goods rule, and the annual-plan exception). The top 5 contains only
  the general rule. That's a **hit** (hit@5 = yes), but **recall@5 = 1/3**. The
  missing exception may change the answer. A high hit rate can hide
  incomplete evidence, so for multi-part questions, check recall.
- **Generation:** **faithfulness / groundedness** (is every claim supported by
  the context?), **answer relevance** (does it answer the question?),
  correctness against a reference answer, and citation accuracy.

**Check yourself.** The correct policy chunk was rank #1 in the retrieved
context, but the answer contradicts it. Retrieval or generation?

**Answer:** Generation. Retrieval did its job. Check the prompt (is it
instructed to use only the documents?), conflicting chunks, context
overload, or the model's reasoning.

---

## 11. RAG vs fine-tuning vs long context

| Need | Best tool |
|---|---|
| Up-to-date or private **knowledge**, citations, per-user permissions | **RAG** |
| Consistent **behaviour, style, format**, or a specialised skill; cheaper or faster inference with a smaller model | **Fine-tuning** (lesson 13) |
| One-off analysis of a document that fits in the window | **Long context** |
| Simple behaviour changes | **Prompting first** (always try this first) |

**Decision rule for interviews:** "RAG for knowledge, fine-tuning for
behaviour. Prompt first, add RAG for facts, fine-tune only when prompting and
RAG can't reach the quality, cost or latency target. They can be combined."

**Check yourself.** A company wants its bot to answer in its brand voice
*and* know its constantly changing product catalogue. What do you propose?

**Answer:** RAG over the catalogue for facts and freshness. For voice, start
with a system prompt plus examples, and fine-tune only if prompting can't get
the style consistent enough.

---

## 12. Beyond basic RAG

- **Agentic RAG:** retrieval is a **tool** the model can call repeatedly,
  rephrasing queries, searching different sources, and deciding when it has
  enough (lesson 08). Better for complex questions, but costlier and slower.
- **Multi-hop questions:** "Which of our suppliers had incidents in the
  region where our largest customer is?" needs several retrievals that
  build on each other.
- **GraphRAG / knowledge graphs:** store entities and relationships for
  questions about connections and global summaries.
- **Structured data:** for numbers in databases, have the model write a
  **SQL query** (text-to-SQL) or call an API, instead of embedding table rows.
- **Caching:** cache answers or retrieval results for frequent questions.

**Frameworks.** You can build RAG with plain SDK calls (best for learning
and control), or use frameworks:
- **LlamaIndex:** data and indexing focused, with many loaders and retrievers.
- **LangChain / LangGraph:** general LLM app and agent orchestration.
- **Haystack:** production pipelines with clear components.
- **RAGFlow:** an open-source RAG engine with strong document parsing and a UI.

Frameworks speed up prototypes but add abstraction. Know the underlying
steps so you can debug them.

**Code: what does this do?**

```python
def answer(question, user):
    q = rewrite_query(question, history=user.history)              # standalone query
    hits = index.search(q, k=40, filter={"allowed_groups": user.groups})  # permission filter
    top = rerank(q, hits)[:5]                                       # precise top 5
    context = "\n".join(f'<doc id="{h.id}" updated="{h.date}">{h.text}</doc>' for h in top)
    reply = llm(SYSTEM_PROMPT, f"<documents>{context}</documents>\nQuestion: {question}")
    cited = set(re.findall(r"\[(doc-[\w-]+)\]", reply))
    if not cited <= {h.id for h in top}:
        log_warning("hallucinated citation", question, reply)
    return reply, top
```

**Answer:** It is a complete RAG query path. It rewrites the question into a
standalone query, retrieves 40 candidates **filtered to documents this user
may access**, reranks to keep the best 5, builds a context with document IDs
and dates, and generates an answer. Then it **checks that every cited ID was
actually provided**, logging a warning if not. It returns the reply plus the
sources for display and evaluation.

---

## 13. The whole pipeline on three documents (runnable, phone-readable)

**Plain English.** A tiny RAG you can run with plain Python (no API keys).
Word overlap stands in for embeddings, and a template stands in for the LLM.
The point is to *see* every intermediate step.

```python
docs = {
    "refunds.md":  "Refunds are available within 30 days of purchase.",
    "digital.md":  "Digital goods cannot be refunded once downloaded.",
    "shipping.md": "Standard shipping takes 3 to 5 business days.",
}
question = "Can I get a refund on a downloaded ebook after 10 days?"

def words(t): return set(t.lower().replace("?", "").replace(".", "").split())

# 1. Retrieve: score each doc by shared words, keep the top 2
scores = {name: len(words(question) & words(text)) for name, text in docs.items()}
top = sorted(scores, key=scores.get, reverse=True)[:2]
print("scores:", scores)
print("retrieved:", top)

# 2. Build the grounded prompt
context = "\n".join(f"[{n}] {docs[n]}" for n in top)
prompt = f"Answer only from the sources and cite them.\n{context}\nQ: {question}"
print(prompt)
```

**Printed output:**

```
scores: {'refunds.md': 1, 'digital.md': 1, 'shipping.md': 1}
retrieved: ['refunds.md', 'digital.md']
Answer only from the sources and cite them.
[refunds.md] Refunds are available within 30 days of purchase.
[digital.md] Digital goods cannot be refunded once downloaded.
Q: Can I get a refund on a downloaded ebook after 10 days?
```

**A good grounded answer:** "No. Although refunds are normally available
within 30 days [refunds.md], digital goods can't be refunded once downloaded
[digital.md]."

**What to notice (the real lesson):**
- **All three documents tie at 1 shared word.** refunds.md matched "days",
  digital.md matched "downloaded", and shipping.md matched "days" too: a
  *related-but-wrong* match. The top 2 only came out right because ties kept
  the original order. That's luck, not retrieval quality. Word overlap
  doesn't know "ebook" ≈ "digital goods" or "refund" ≈ "refunded"; real
  embeddings (lesson 04), hybrid search and reranking fix this.
- With **top-1**, the model would see only the 30-day rule and answer
  **"Yes"**: a **retrieval failure**, not a generation failure. The model
  faithfully used the wrong evidence.
- This question needs **two** passages. Top-1 = hit@1 yes, but recall@1 = 1/2,
  and the missing exception flips the answer (lesson 06).
- Add a question the documents can't answer ("Do you ship to Mars?"). A good
  system says "I don't know" rather than guessing.

---

## Boss fight

An HR chatbot at a 10,000-person company gives wrong answers about parental
leave. Investigation: the leave policy PDF is a scanned document; there are
three versions (2023, 2025, 2026) in the index; managers and employees have
different policies; and the bot sometimes answers from general knowledge
("in the US, FMLA provides…").

**Your plan:**
- **Parsing:** OCR or a document parser for the scanned PDF, and verify the
  extracted text.
- **Versions:** keep only the current version (or mark it current in
  metadata), delete old chunks, and include the date in the context.
- **Different policies:** a metadata filter by employee type or location,
  enforced in code, plus query rewriting to include role or location.
- **General-knowledge answers:** a grounded prompt ("only from provided
  documents; otherwise say so and link HR"), plus a faithfulness check.
- **Measure:** 50 real HR questions with correct answers and source docs.
  Track recall@5 for retrieval and faithfulness/correctness for generation,
  before and after each fix.

---

## Interview practice (answer out loud)

**Q1. Explain RAG end to end.**

**Model answer:** "RAG has an offline indexing pipeline and an online query
pipeline. Offline, we load and parse documents, clean them, chunk them,
optionally add context to each chunk, embed the chunks, and store the vectors
with text and metadata like source, date and permissions. Online, we rewrite
the user's question into a standalone query and retrieve candidates with
hybrid search and permission filters. A cross-encoder reranks them, and we
put the top few into a prompt that tells the model to answer only from those
documents, cite them, and say when it doesn't know. Then we validate the
citations and log everything for evaluation."

**Q2. A RAG system gives a wrong answer. How do you debug it?**

**Model answer:** "First, look at what was retrieved. If the correct
information wasn't in the context, it's a retrieval problem. I'd check
whether the document was ingested and parsed correctly, whether stale
versions exist, the chunking, the query phrasing, filters, and ranking. Fixes
include query rewriting, hybrid search, a reranker, or better chunking. If
the right chunk was retrieved but the answer is still wrong, it's
generation: the model ignored or misread the context, there was too much
noise, or conflicting chunks. Then I'd tighten the prompt, reduce context or
use a stronger model. I'd track recall@k and faithfulness separately on a
labelled set."

**Q3. How do you choose chunk size?**

**Model answer:** "It's a precision-versus-context trade-off. Small chunks
match precisely but lose context, and large chunks keep context but blur
topics and waste tokens. I'd start with structure-aware chunks of a few
hundred tokens with some overlap, respecting headings and tables, then tune
on a retrieval eval set measuring recall@k. Adding a short contextual
summary to each chunk, as in Anthropic's contextual retrieval, often helps a
lot."

**Q4. What is reranking and why use it?**

**Model answer:** "Embedding retrieval uses a bi-encoder, which embeds the
query and documents separately. That's fast but coarse. A reranker,
usually a cross-encoder, reads the query and each candidate together and
scores relevance much more accurately, especially for intent and negation.
Because it's slower, we retrieve broadly, maybe 30 to 50 candidates, then
rerank down to the top few. It's often the single best quality upgrade."

**Q5. RAG or fine-tuning?**

**Model answer:** "RAG for knowledge, fine-tuning for behaviour. If the need
is current or private facts with citations and per-user permissions, RAG
wins: it's fresh, cheap to update and traceable. Fine-tuning helps with
consistent style, format or a specialised skill, or with distilling to a
smaller, faster model. I'd always start with prompting, add RAG for facts,
and only fine-tune when evals show prompting and RAG can't hit the target.
They also combine well."

**Q6 (FDE). A customer's RAG pilot works in the demo but fails on real
employee questions. What do you do in week one?**

**Model answer:** "Collect 50 to 100 real failing questions and look at the
traces. Then label each failure: missing or badly parsed data,
stale versions, retrieval misses, permission issues, or generation errors.
Usually the biggest wins are in ingestion and parsing of their messy PDFs
and in query rewriting for chat follow-ups. I'd turn those questions into an
eval set, fix the top failure category first, and report the improvement
with numbers, like recall@5 going from 60% to 85%."
