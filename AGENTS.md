# AGENTS.md

Shared instructions for every coding agent working in this repo (Codex reads this
natively; CLAUDE.md should point here).

## Goal

Help the learner build and retain the fundamentals of AI engineering before moving
on to agentic systems and model orchestration. Success means being able to open a
lesson on a phone, understand a concept visually, apply it in a quiz, and revisit
it later. Keep the curriculum focused enough that the learner can spend study time
learning instead of sorting through links.

## Learning experience

**The learner only picks a topic; the content comes to them.** The learner does
not want to open source URLs, compare resources, or sort through links. The
agent reads the primary sources and writes complete, self-contained lessons
(explanation, worked example, quiz with feedback, interview Q&A) in `lessons/`,
then delivers them to the phone (NotebookLM for video and quizzes; a Claude or
ChatGPT project using `project_instructions/` for chat teaching). Point the learner
to an outside course only when one source fully covers a topic and is worth
following as-is; then name exactly one.

The learner uses an iPhone (Anki for iOS is paid; prefer free alternatives).

The learner wants to study on a phone for free. Check what a free account can
actually finish, including quiz and video limits and any model or hosting costs.
Use the LinkedIn posts as leads. Use primary sources to teach and verify concepts.

- Give each small concept its own plain-English explanation, visual or worked
  example, and question with feedback. Teach the vocabulary used in the answer.
- Support topic quizzes and a random mixed quiz across previously studied topics.
  Revisit missed questions over time. Explain why each answer works.
- Create short lesson videos that demonstrate a mechanism step by step. Make
  the explanation and quiz independently usable while video generation is phased in.
- Keep both knowledge and material fresh. Revisit older lessons for retention.
  Track the source, review date, and relevant version for changing technical claims.
  When a source changes, review affected lessons, quiz answers, and videos together.
- Make the learner interview-ready for AI engineer and forward deployed engineer
  (FDE) roles. End each lesson with likely interview questions and a model
  answer to practice aloud. Mix in real questions from public question banks
  and customer-scenario prompts from time to time.
- Start with a free existing app or reusable project if it fits. If building,
  discuss the architecture first and aim for eventual App Store or Google Play
  installation. Explain release decisions for a first-time app publisher.

## Curriculum

Each bullet below is a group of small lessons. Begin with the prerequisites for
the current question. Use one provider, framework, or database for the worked
example and keep the alternatives available for comparisons. Long vendor or tool
lists are covered as one short comparison lesson, not one lesson per product.
Study order and lesson files are listed in lessons/00-course-guide.md (A3):
groups 1, 3, 4, 6, 7, 12, 8, 9, 5, 11, 14, 2, 13, 10, then an interview drill bank.

1. **The AI engineer's role.** Responsibilities, impact on a product, AI engineer
   versus ML engineer, AI versus AGI, ML versus deep learning, and when a model
   helps. Introduce training, inference, LLMs, embeddings, retrieval, and agents.
2. **Model and data foundations.** Python, NumPy, pandas, and scikit-learn as
   needed. Features, labels, vectors, dot products, probabilities, classification,
   regression, loss, gradient descent, generalization, data splits, leakage, and
   overfitting. Connect neurons and layers to CNNs, RNNs, transformers, attention,
   pretraining, and next-token prediction.
3. **Tokens and generation.** Trace text through a particular tokenizer into token
   IDs, embeddings, model scores, probabilities, a selected next token, and decoded
   text. Show how whitespace, language, and tokenizer choice change the split.
   Explain context windows, input and output budgets, temperature, top-k, top-p,
   repetition penalties, streaming, latency, and cost.
4. **Directing an LLM.** Input formats, system instructions, user messages, roles
   and behavior constraints, zero-shot and few-shot examples, chain-of-thought
   as a reasoning concept, and ReAct as a tool-use pattern. Cover structured
   output, schema validation, function calling, prompt caching, and dynamic
   retrieval filters. Trace who actually executes a requested function.
5. **Choosing and calling models.** Proprietary, open-weight, open-source, hosted,
   and self-hosted models. Compare capabilities, licensing, privacy, latency, and
   cost across Claude, Gemini, GPT and reasoning models, Llama, Mistral, Cohere,
   Gemma, Qwen, and DeepSeek. Cover HTTP APIs versus SDKs, requests, responses,
   authentication, rate limits, retries, and errors. Examples include OpenAI
   Responses, Claude Messages, Gemini, OpenAI-compatible APIs, OpenRouter,
   Hugging Face Hub and Inference SDK, Transformers.js, Ollama, and LM Studio.
   Add reasoning models and test-time compute; serving and inference
   optimization (KV cache, batching, quantization, vLLM, API versus self-hosting);
   cost engineering (token economics, caching, batch APIs, model routing); and
   the backend basics around a model call (a small web API, async calls, queues).
6. **Embeddings and vector search.** Encode text as vectors, compare similarity,
   build an index, run a nearest-neighbor query, and explain an unexpected match.
   Cover semantic search, recommendations, anomaly detection, and classification.
   Compare embedding models from OpenAI, Cohere, Gemini, Jina, and Sentence
   Transformers on Hugging Face. Try one index or store drawn from FAISS, Chroma,
   Pinecone, Weaviate, LanceDB, Qdrant, Supabase, or MongoDB Atlas.
7. **Retrieval-augmented generation (RAG).** Follow a document through chunking,
   embeddings, indexing, retrieval, filtering, reranking, grounded generation,
   and citation. Identify whether a bad answer came from retrieval or generation.
   Compare RAG with fine-tuning. Implement a small example with an SDK before
   comparing LangChain, LlamaIndex, Haystack, and RAGFlow. Cover connecting to
   real customer data: ingestion, document parsing (PDFs, OCR), access control,
   and re-indexing when documents change.
8. **Context and harness engineering.** Prompt engineering shapes instructions.
   Context engineering selects and organizes the information available on each
   call. Trace context sources, state, history, memory, long-context limits,
   compaction, isolation, context layers, and multi-agent sharing. Examine stale,
   conflicting, or untrusted context and evaluate its effect. Explore catalogs
   and context sources such as DataHub, Atlan, PostHog, and Modus where relevant.
   Harness engineering covers the software around the model. Trace one request
   through tool definitions, permissions, execution loop, state, retries, stop
   conditions, logging, and evaluation. Explain where skills and apps fit.
9. **Agents and MCP.** Choose between a fixed workflow and an agent. Build a small
   manual tool loop, then study planning, orchestration, memory, and multi-agent
   handoffs. Compare OpenAI AgentKit and Agents SDK, Claude Agent SDK, LangGraph,
   Google ADK, and Vertex AI Agent Builder. An API defines how software interacts.
   Model Context Protocol (MCP) standardizes how a host's client discovers and
   uses tools, resources, and prompts from a server. Draw a host calling a tool
   through MCP and the server calling a conventional API. Cover data and transport
   layers, local and remote servers, and implementing both client and server.
   Cover agent failure modes and agent evaluation, and shipping MCP servers,
   sub-agents, and skills as reusable deliverables for a customer.
10. **Multimodal and coding applications.** Image understanding and generation,
    video understanding, speech recognition, speech synthesis, and modality-specific
    evaluation. Use vision models, DALL·E, Whisper, Gemini image generation
    (Nano Banana), and Hugging Face models as examples. Compare direct SDK calls
    with LangChain and LlamaIndex. Examine AI-assisted coding and “vibe coding”
    with Claude Code, Gemini, Codex, OpenCode, Cursor, and Replit.
11. **Safety, ethics, and AI governance.** Governance means deciding who owns a
    system, what uses are acceptable, what evidence is required before release,
    and who responds when something goes wrong. Follow a feature through risk
    review, data permissions and retention, bias checks, human oversight, audit
    records, and incident response. Cover privacy, prompt injection defenses,
    defensive testing, input and output constraints, moderation, and appropriate
    use of pseudonymous end-user identifiers. Explain what each control protects.
    Treat guardrails as a named pattern, and cover secrets and PII handling.
12. **Evaluation and observability.** Build a small labeled evaluation set and
    compare deterministic checks, human judgments, and model-based grading.
    Separate retrieval quality from answer quality. Cover regression tests,
    tracing, logging, cost and latency, production monitoring, and feedback.
    Compare LangSmith, Langfuse, Helicone, Arize, DeepEval, and RAGAS. Cover
    golden datasets, rubrics, checking an LLM judge against human labels,
    offline versus A/B testing, and evals as the release gate. Teach a first
    slice early (right after group 4), since employers measure AI engineers by evals.
13. **Fine-tuning.** Explain how changing weights differs from providing examples
    in a prompt or retrieving current facts. Cover training examples, supervised
    fine-tuning, adapters, held-out evaluation, cost, and when to keep a baseline.
    Include dataset engineering: collecting, cleaning, and synthesizing examples.
14. **Customer delivery and system design (FDE skills).** Discovery interviews,
    scoping a vague request into success metrics, prototype to production,
    scope, speed and quality trade-offs, demos, design docs, and reporting
    field feedback. Practice LLM system design end to end (for example a RAG
    assistant or support agent for a customer), product sense and UX for AI, and
    user-feedback loops. Rehearse customer-scenario interview rounds such as
    "the RAG bot hallucinates: what do you do in the first 48 hours?"

## Lesson format

One Markdown file per curriculum group in `lessons/` (see
`lessons/01-ai-engineer-role.md` as the model):

- Front matter: id, group, title, status (draft or approved), reviewed date,
  and sources (name, url, version).
- An intro line, then a **"Guide for NotebookLM"** section. It gives the course
  context, the learner profile, the tutor role ("teach only from this source"),
  and specific instructions for Video/Audio Overviews, Quiz/Flashcards and
  interview-practice chat. Tailor the video and diagram cues to the lesson.
- Small ideas, each with a plain explanation, key words, an example, and a
  check-yourself question with the answer and why.
- "Code: what does this do?" snippets with answers where relevant.
- A "Boss fight": one hard combined scenario with a worked plan.
- Interview practice: 4–6 questions with spoken-style model answers,
  including one FDE customer scenario.

Delivery: `python3 scripts/lesson_to_doc.py <lesson> <out.md>`, then upload
the output as a Google Doc into the Drive folder "AI Fundamentals" through the
Drive connector. The connector can't edit a Doc's text in place. To refresh a
lesson, create the new Doc, trash the old one, and ask the learner to swap the
source in NotebookLM.

## Proposed first build if existing tools fall short

Prototype a phone-installable web app with one tokenization lesson. Store lessons,
questions, explanations, and source references as versioned files. Render a short
captioned animation from the lesson's worked example during authoring and reuse it
on every playback. This makes video creation possible without a paid video API.
Keep progress on the device. Draw a random quiz without duplicates from completed
topics and offer missed items again on later days. Once several lessons exist,
check their upstream sources periodically, flag meaningful changes for review,
and rebuild the affected content when approved. Decide on store packaging after
testing this learning loop on the learner's phone.

## Conventions
- Small, focused changes. Run the tests before finishing.
- Never write secrets into files; read keys from env vars or the OS keychain.
- After work that changes files, update HANDOFF.md and append one line to decisions.log.
  Plain questions need no update. Keep HANDOFF.md short (under ~60 lines): it is read
  at every handover, so move old detail to decisions.log.
