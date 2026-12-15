---
id: 04-embeddings-and-vector-search
group: 6
title: "Embeddings and vector search"
status: draft
reviewed: 2026-12-06
sources:
  - name: Pinecone Learning Center (vector search, HNSW, hybrid search articles)
    url: https://www.pinecone.io/learn/
    version: checked 2026-12
  - name: Sentence Transformers documentation (Hugging Face)
    url: https://www.sbert.net/
    version: checked 2026-12
  - name: MTEB, Massive Text Embedding Benchmark leaderboard (Hugging Face)
    url: https://huggingface.co/spaces/mteb/leaderboard
    version: checked 2026-12
  - name: Malkov & Yashunin, "Efficient and robust approximate nearest neighbor search using HNSW graphs"
    url: https://arxiv.org/abs/1603.09320
    version: 2016/2018
  - name: FAISS documentation (Meta)
    url: https://github.com/facebookresearch/faiss/wiki
    version: checked 2026-12
  - name: Microsoft, Generative AI for Beginners, lesson 08 (search apps)
    url: https://github.com/microsoft/generative-ai-for-beginners
    version: main branch, checked 2026-12-05
---

# Lesson 04: Embeddings and vector search

You don't need to open any link above. This lesson is the whole lesson.
It explains how computers search by **meaning** instead of exact words. That
idea powers RAG (lesson 05), recommendations, deduplication, and agent memory.

**Short on time (10 minutes)?** Read ideas 1, 2 and 5, then close the lesson and explain out loud how a query like "I can't log in" finds the password-reset article, from embedding to top-k results.

## Guide for NotebookLM (how to use this source)

Follow the course rules in source 00. For this lesson:
- **Video plan (8–10 min):** a hook ("How does a search for 'I can't log in'
  find a doc titled 'Password reset'?"). Draw a **2-D map of meaning** with
  dots for sentences, where similar ones are close together (idea 1). Show
  the cosine angle picture (idea 2), then the index pipeline (idea 5): embed
  documents → store vectors + metadata → embed the query → nearest neighbours
  → results. Show the HNSW "highway layers" picture (idea 6).
- **Quiz focus:** choosing similarity metrics, why the same embedding model
  must be used for queries and documents, exact vs approximate search
  trade-offs, hybrid search, and explaining surprising matches. Include the
  code snippets.
- **Debate idea:** "Keyword search vs semantic search."
- **Customize text for Video:** *"Teach only lesson 04. Use a 2-D map of
  meaning with dots for sentences. Show how a query finds its nearest
  neighbours. End with an interview recap."*

---

## 1. What an embedding is

**Plain English.** An **embedding** is a list of numbers (a **vector**) that
represents the *meaning* of a piece of text (or an image, or audio). An
**embedding model** is trained so that texts with similar meaning get vectors
that are **close together**, and unrelated texts get vectors that are far
apart.

Picture a map where every sentence is a dot. "How do I reset my password?"
and "I forgot my login" are neighbours. "Best pizza in Rome" is far away.
Real embeddings have hundreds or thousands of dimensions (common sizes are
384, 768, 1,024, 1,536 or 3,072), but the idea is the same as a 2-D map.

**Embeddings vs the LLM's internal token embeddings.** Lesson 02 mentioned
that LLMs turn each *token* into a vector internally. The embeddings in this
lesson are different. A dedicated **embedding model** turns a *whole piece of
text* into one vector, built specifically for comparing meanings.

**Key words**
- **Vector:** an ordered list of numbers, for example [0.12, -0.53, 0.88, …].
- **Dimension:** how many numbers are in the vector.
- **Embedding model:** a model that converts text (or other data) into
  vectors for similarity comparison.
- **Semantic:** about meaning, not exact wording.

**Check yourself.** Two sentences share no words but mean the same thing.
Would their embeddings be close?

**Answer:** Yes, if the embedding model is good. Capturing meaning beyond
shared words is the whole point, and it's the advantage over keyword search.

---

## 2. Measuring similarity: cosine, dot product, distance

**Plain English.** To compare two vectors, you compute a **similarity score**.

- **Cosine similarity:** measures the **angle** between two vectors and
  ignores their length. Ranges from -1 (opposite) through 0 (unrelated) to 1
  (same direction). It is the most common choice for text.
- **Dot product:** multiply matching numbers and add them up. If the vectors
  are **normalized** (length 1), the dot product equals cosine similarity, and
  it's faster to compute.
- **Euclidean (L2) distance:** the straight-line distance between the points.
  Smaller means more similar.

**Worked example (tiny 3-D vectors):**

```
A = [1, 2, 2]     |A| = sqrt(1+4+4) = 3
B = [2, 4, 4]     |B| = 6       (same direction as A, twice as long)
A·B = 1*2 + 2*4 + 2*4 = 18
cosine(A, B) = 18 / (3*6) = 1.0  → identical direction = same meaning
```

**Code: what does this do?**

```python
import numpy as np

def cosine(a, b):
    a, b = np.asarray(a), np.asarray(b)
    return a @ b / (np.linalg.norm(a) * np.linalg.norm(b))

q = embed("I can't log in")
docs = {"reset": embed("How to reset your password"),
        "pizza": embed("Best pizza recipes")}
print({name: round(cosine(q, v), 3) for name, v in docs.items()})
```

**Answer:** It defines cosine similarity (dot product divided by the
product of the vector lengths), embeds a query and two documents, and
prints a similarity score for each. You'd expect "reset" to score much
higher than "pizza". (`embed` stands for any embedding model call.)

**Practical rule:** use the metric the embedding model was trained for
(usually cosine). Many models output normalized vectors, so dot product and
cosine give the same ranking.

**Check yourself.** Your vectors are normalized to length 1. Cosine or dot
product?

**Answer:** Either gives the same ranking, since for unit vectors they are
equal. Dot product is slightly cheaper, so vector databases often use it.

---

## 3. Choosing an embedding model

**Plain English.** Embedding models differ in quality, languages,
dimensions, max input length, price and whether you can run them yourself.

| Option (examples, late 2026) | Type | Notes |
|---|---|---|
| OpenAI text-embedding-3 family | Hosted API | Popular; supports shortening the vector dimension |
| Cohere Embed | Hosted API | Strong multilingual; separate "query" vs "document" input types |
| Google Gemini embedding | Hosted API | Multilingual; integrates with Google Cloud |
| Voyage AI | Hosted API | Anthropic's recommended embedding partner; domain models (code, law, finance) |
| Jina embeddings | API or open weights | Long inputs, multilingual |
| Sentence Transformers on Hugging Face (e.g. BGE, E5, GTE, MiniLM families) | Open, self-hosted | Free to run; small ones work on a laptop |

**How to choose:**
1. **Check the MTEB leaderboard** for the task type (retrieval,
   classification, clustering) and languages, but **always test on your own
   data**. Benchmarks don't match every domain.
2. **Dimensions vs cost.** Bigger vectors can be more accurate but cost more
   storage and are slower to search. Some models (Matryoshka-style) let you
   truncate vectors to smaller sizes with little loss.
3. **Max input length.** Longer text gets cut off silently. Chunk documents
   to fit (lesson 05).
4. **Privacy and hosting.** Sensitive data might require a self-hosted open
   model.
5. **Query vs document modes.** Some models expect a prefix or input type
   (for example "query:" vs "passage:"). Using them correctly matters.

**The golden rule.** Queries and documents **must be embedded with the same
model (and version)**. Vectors from different models live in different
"maps"; comparing them is meaningless. **Switching models means re-embedding
everything.**

**Check yourself.** You upgrade your embedding model but only re-embed new
documents. What happens?

**Answer:** Search breaks for old documents. New query vectors come from a
different space than the old document vectors, so similarity scores are
meaningless. Re-embed the whole corpus, ideally into a new index, then swap.

---

## 4. Keyword search vs semantic search vs hybrid

**Plain English.**
- **Keyword (lexical) search** (for example **BM25**) matches the exact words
  in the query, weighted by how rare they are. It's great for names, codes,
  IDs and exact phrases ("error E1043", "SKU-88412"), and it's predictable.
- **Semantic (vector) search** matches meaning: synonyms, paraphrases, other
  languages. It can miss exact identifiers, and it sometimes returns
  "related but wrong" results.
- **Hybrid search** runs both and merges the results, for example with
  **reciprocal rank fusion (RRF)**, which combines rankings rather than raw
  scores. In production RAG it is usually the best default.

**Example.** The query "refund policy for order E1043":
- Keyword finds docs containing "E1043".
- Semantic finds docs about refund policies.
- Hybrid finds both. That's what you want.

**Check yourself.** Users search for product part numbers like "XJ-2200",
and semantic search returns similar-sounding but wrong parts. Fix?

**Answer:** Add keyword search (hybrid), or exact-match filters on the part
number field. Embeddings are weak at exact identifiers.

---

## 5. Building a vector index and querying it

**Plain English.** The pipeline:

```
INDEXING (offline, when documents change)
documents → split into chunks → embed each chunk → store (vector + text + metadata)

QUERYING (every request)
user query → embed (same model) → find nearest vectors (top-k) → optional metadata filter
           → return chunks + scores
```

**Metadata** is extra info stored with each vector: source, date, product,
language, access permissions. **Filters** use it to narrow the search
("only 2026 docs, only the documents this user is allowed to see"). For
security, **permission filters must be applied by your code**, never left to
the model.

**Code: what does this do?**

```python
from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")        # small open embedding model
chunks = ["Reset your password from the login page.",
          "Refunds are processed within 5 business days.",
          "Our office is closed on public holidays."]
doc_vecs = model.encode(chunks, normalize_embeddings=True)

query_vec = model.encode(["how long do refunds take?"], normalize_embeddings=True)[0]
scores = doc_vecs @ query_vec                          # dot = cosine (normalized)
top = np.argsort(scores)[::-1][:2]                     # top-2 nearest
for i in top:
    print(round(float(scores[i]), 3), chunks[i])
```

**Answer:** It loads a small open embedding model and embeds three chunks as
normalized vectors. Then it embeds the query with the same model, scores
every chunk by dot product (equal to cosine, because the vectors are
normalized), and prints the two best matches. The refunds chunk should rank
first. This is an **exact (brute-force)** search: it compares against every
vector.

**Check yourself.** Why is the `normalize_embeddings=True` important when
using `@` (dot product) for scoring?

**Answer:** With normalized vectors, the dot product equals cosine
similarity. Without normalization, longer vectors would score higher just
because of their length, not their meaning.

---

## 6. Exact vs approximate nearest neighbour (ANN) search

**Plain English.** Comparing the query to **every** vector (exact, also
called brute force or "flat") is perfect but slow at millions of vectors.
**Approximate nearest neighbour (ANN)** indexes find *almost* the best matches
much faster, trading a little accuracy for big speed gains.

**Common ANN index types:**
- **HNSW (Hierarchical Navigable Small World):** a multi-layer graph. Upper
  layers are like highways with long jumps between distant points; lower
  layers are local streets. A search starts at the top, zooms toward the
  right neighbourhood, then refines. It is very fast with high recall, but
  uses a lot of memory. It is the most common default in vector databases.
- **IVF (inverted file index):** clusters the vectors into buckets, then
  searches only the few buckets closest to the query.
- **PQ (product quantization):** compresses vectors to save memory, at some
  cost in accuracy. Often combined with IVF.

(Managed services sometimes use their own proprietary index designs. The
trade-offs are the same.)

**The key trade-off: recall vs latency vs memory.**
- **Recall@k:** of the true top-k nearest neighbours, how many the index
  actually found. 0.95 means it found 95% of them.
- Index settings (for example HNSW's `ef_search`) trade recall for speed.
  Measure them on your data.

**Rule of thumb:** up to tens of thousands of vectors, exact search is often
fine. Use ANN for millions, or when latency matters at scale.

**Check yourself.** Retrieval quality dropped after switching from flat to
HNSW with very aggressive speed settings. What happened?

**Answer:** Recall dropped. The approximate search is now missing some true
nearest neighbours. Increase the search breadth (for example `ef_search`)
and measure recall against exact search on a sample of queries.

---

**Two different "recalls" (don't mix them up in an interview).**
- **ANN recall** (this lesson): did the *approximate* index return the same
  neighbours an *exact* search would? It measures the index.
- **Retrieval recall** (lessons 05 and 06): did the system return the
  passages a *person marked relevant*? It measures usefulness.

An index can have 99% ANN recall (it finds the true nearest vectors) and the
customer can still get poor results, because the nearest vectors aren't the
right answers (a weak embedding model, bad chunks, or a query that needs an
exact ID). Fixing that needs better embeddings, chunking or hybrid search,
not a faster index.

---

## 7. Vector stores: libraries vs databases

**Plain English.** You need somewhere to store vectors and search them.

| Option | What it is | Good for |
|---|---|---|
| **FAISS** | A library (by Meta), not a database | Fast in-process search, research, batch jobs |
| **Chroma** | Lightweight open-source vector DB | Prototypes, local development |
| **LanceDB** | Embedded, file-based vector DB | Local or serverless apps, large data on disk |
| **Qdrant** | Open-source vector DB (self-host or cloud) | Production, rich filtering |
| **Weaviate** | Open-source vector DB with hybrid search built in | Production, hybrid search |
| **Pinecone** | Fully managed vector DB service | Production without running infrastructure |
| **pgvector (Postgres), e.g. via Supabase** | A vector extension for Postgres | Teams already on Postgres; vectors live next to relational data |
| **MongoDB Atlas Vector Search** | Vectors inside MongoDB | Teams already on MongoDB |

**How to choose:** start with what your team already runs (Postgres → pgvector
is often enough). Use a dedicated vector DB when you need very large scale,
advanced filtering, hybrid search, or a managed service. A **library**
(FAISS) needs you to handle persistence, updates and filtering yourself.
A **database** handles storage, updates, metadata filters, replication and
access control.

**Check yourself.** A startup has 50,000 support articles, already uses
Postgres, and has a small team. What do you recommend?

**Answer:** pgvector in their existing Postgres. The scale is small, it's one
less system to run, and vectors sit next to the article metadata. Revisit
the choice only if scale or features demand it.

---

## 8. What else embeddings are used for

**Plain English.** Anything where "similar meaning" is useful:
- **Semantic search and RAG:** find relevant passages (lesson 05).
- **Recommendations:** "users who read this article might like…", based on
  the nearest articles or a user's average taste vector.
- **Clustering:** group thousands of feedback comments into themes.
- **Classification:** embed the text, then train a simple classifier, or
  assign the label whose example embeddings are nearest. This is cheap,
  fast, and often good enough.
- **Anomaly detection:** items far from all clusters may be unusual (fraud,
  a new bug type).
- **Deduplication:** near-identical vectors mean near-duplicate content.
- **Agent memory:** store past facts and retrieve the relevant ones later
  (lesson 07).

**Check yourself.** You need to sort 100,000 support tickets into 12 known
categories cheaply. Is an LLM call per ticket the only option?

**Answer:** No. Embed the tickets and train a lightweight classifier on a few
hundred labelled examples, or use nearest-label similarity. It's far cheaper
and faster than LLM calls, and you can fall back to an LLM for low-confidence
cases.

---

## 9. Explaining an unexpected match

**Plain English.** Vector search fails in characteristic ways. Know them for
debugging and interviews:
1. **Topic vs answer:** "How do I *cancel* my subscription?" matches "How do
   I *start* a subscription?" because both are about subscriptions.
   Embeddings capture topic strongly and intent less reliably.
2. **Negation:** "flights *without* layovers" may match "flights with
   layovers". Embeddings often blur "not".
3. **Exact identifiers:** codes and names are poorly represented (use hybrid,
   idea 4).
4. **Short or vague queries:** "pricing" matches many things weakly.
5. **Domain jargon:** a general model may not know that "PTO" means
   paid time off in your company.
6. **Chunking problems:** the answer was split across chunks, or buried in a
   huge chunk about something else (lesson 05).
7. **Wrong model or version mix:** query and documents embedded differently
   (idea 3).

**Fixes:** hybrid search, metadata filters, **reranking** (a second model that
re-scores the top results; lesson 05), better chunking, query rewriting, a
domain-tuned embedding model, and evaluation with labelled query → correct
document pairs.

**Check yourself.** Users asking "how to *close* my account" get the "open an
account" article first. Two fixes?

**Answer:** Add a **reranker** that reads the query and documents together
(better at intent), and/or hybrid search. Also check that a "close account"
article exists and is chunked well. Then measure with a retrieval eval
set.

---

## Boss fight

A legal-tech customer builds semantic search over 2 million contract
clauses. Complaints: searches for clause IDs like "§ 4.2(b)" fail, results
include clauses from clients the user shouldn't see, and latency is 3
seconds.

**Your plan:**
- **IDs fail:** add hybrid search (BM25 + vectors) or exact-match filters on
  clause IDs.
- **Wrong clients' clauses:** a security bug. Apply **permission metadata
  filters in code** on every query (tenant or client ID). Never rely on the
  model. Audit the logs.
- **Latency:** use an ANN index (for example HNSW) tuned for the recall you
  need, filter before searching where supported, check that the vector size
  is reasonable, and cache frequent queries.
- **Quality:** build a labelled set of queries → correct clauses. Measure
  recall@k before and after the changes, and add a reranker for the top
  results.

---

## Interview practice (answer out loud)

**Q1. What are embeddings, and how does vector search work?**

**Model answer:** "An embedding is a dense vector that represents meaning.
An embedding model maps similar texts to nearby vectors. For vector search,
we chunk and embed documents offline and store the vectors with metadata in
an index. At query time we embed the query with the same model and find the
nearest vectors by cosine or dot-product similarity. At scale we use an
approximate nearest-neighbour index like HNSW, then optionally filter by
metadata and rerank."

**Q2. Cosine similarity vs dot product vs Euclidean distance?**

**Model answer:** "Cosine measures the angle and ignores magnitude. The dot
product includes magnitude, but equals cosine when vectors are normalized,
which many embedding models do. Euclidean is the straight-line distance. In
practice I use whatever the model was trained for, usually cosine, and
normalize so the dot product is fast and equivalent."

**Q3. What is ANN, and what's the trade-off?**

**Model answer:** "Approximate nearest-neighbour search finds most of the true
nearest neighbours much faster than comparing against every vector. HNSW
builds a layered graph you navigate from coarse to fine. IVF clusters
vectors and searches only nearby clusters, and PQ compresses vectors. You
trade some recall for speed and memory, and tune parameters like
`ef_search` while measuring recall@k against exact search."

**Q4. When would you use hybrid search?**

**Model answer:** "Almost always in production retrieval. Keyword search
like BM25 excels at exact terms: IDs, names, error codes. Semantic search
handles paraphrases and synonyms. Running both and merging with reciprocal
rank fusion covers each one's blind spots, especially for enterprise data
full of identifiers."

**Q5. Your semantic search returns 'related but wrong' results. How do you
debug it?**

**Model answer:** "Look at the actual failing queries and top results. Common
causes are topic-versus-intent confusion, negation, exact identifiers, bad
chunking, or a model that doesn't know the domain's jargon. I'd build a
small labelled set of queries and correct documents, measure recall@k, then
try hybrid search, a reranker, better chunking, query rewriting or a
different embedding model, changing one thing at a time."

**Q6. How do you choose a vector database?**

**Model answer:** "Start from the team's existing stack and scale. If they're
on Postgres with modest scale, pgvector avoids a new system. I'd pick a
dedicated vector database like Qdrant, Weaviate or Pinecone for very large
scale, heavy filtering, built-in hybrid search, or a managed service.
Whatever I choose needs metadata filtering for permissions and a plan for
re-indexing when the embedding model changes."
