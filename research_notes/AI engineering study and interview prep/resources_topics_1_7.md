# Free curated learning resources for curriculum groups 1-7 (judged as of 2026-12-05)

Method note: GitHub star counts and last-push dates were pulled live with `gh api` on 2026-12-05 (shown as "GitHub API, 2026-12-05"). Items marked **[unverified]** come from prior knowledge and were not re-checked in this session. Treat them as leads to confirm, not as facts.

Live GitHub data (stars / last push / archived), 2026-12-05:
| Repo | Stars | Last push | Archived |
|---|---|---|---|
| microsoft/generative-ai-for-beginners | 124,916 | 2026-12-05 | no |
| rasbt/LLMs-from-scratch | 109,598 | 2026-12-05 | no |
| mlabonne/llm-course | 85,512 | 2026-02-05 | no |
| openai/openai-cookbook | 77,670 | 2026-12-05 | no |
| anthropics/prompt-eng-interactive-tutorial | 40,250 | 2026-08-28 | no |
| huggingface/agents-course | 35,906 | 2026-12-01 | no |
| NirDiamant/RAG_Techniques | 30,661 | 2026-11-02 | no |
| karpathy/nn-zero-to-hero | 26,186 | 2024-08-18 | no |
| fastai/fastbook | 25,542 | 2026-10-12 | no |
| anthropics/courses | 23,628 | 2026-08-28 | **yes (archived)** |
| chiphuyen/aie-book | 18,527 | 2026-07-03 | no |
| DataTalksClub/llm-zoomcamp | 7,832 | 2026-11-26 | no |
| huggingface/course (LLM Course) | 4,415 | 2026-11-17 | no |
| kamranahmedse/developer-roadmap (roadmap.sh; API now resolves to nilbuild/developer-roadmap) | 373,360 | 2026-12-04 | no |

## Which resource is the clearest, most current single entry point for each group?

### Takeaway
No single source wins every group. The best phone-friendly picks are short videos or text pages from primary sources: 3Blue1Brown and Karpathy for mechanisms, Google ML Crash Course for ML basics, provider docs (Anthropic or OpenAI) for prompting and API calls, Pinecone Learn for vector search, and DataTalksClub LLM Zoomcamp for RAG. Microsoft's Generative AI for Beginners is the best free backup across groups 1 and 4-7.

### Cited Findings

**Group 1: The AI engineer's role**
- BEST: Microsoft *Generative AI for Beginners*, lessons 01 (Intro to GenAI and LLMs) and 02 (Exploring and comparing LLMs). https://github.com/microsoft/generative-ai-for-beginners. Format: text README per lesson plus a short video per lesson. Time: about 1-2 h for these two lessons [estimate]. Free in full. Current: last push 2026-12-05, 124.9k stars. Why: short, plain-English, with a video for each lesson and a matching later lesson for each group (prompting, function calling, search, RAG, open models). — [GitHub repo README](https://github.com/microsoft/generative-ai-for-beginners); GitHub API, 2026-12-05
- BACKUP: swyx, "The Rise of the AI Engineer" (Latent Space, June 2023). Text, about 20 min. Free. It is the essay that defined the AI engineer role as distinct from ML engineer and prompt engineer. It is dated, so treat it as history, not current practice. — [Latent Space wiki](https://latent.space/wiki/ai-engineer-e6301034/); [essay page](https://latent.space/p/ai-engineer/?open=false); [RedMonk interview 2025 on how swyx defines the role](https://redmonk.com/blog/2025/07/23/shawn-swyx-wang-ai-engineer/)
- BACKUP: Chip Huyen *AI Engineering* (O'Reilly, 2025). The book is **paid**. Free extras in the repo: ToC, chapter summaries, study notes, a resources list, case studies. Its stated scope includes "Should I build this AI application?", when to fine-tune, and RAG versus agents. The repo says it is "NOT a tutorial book." Repo last push 2026-07-03. — [chiphuyen/aie-book README](https://github.com/chiphuyen/aie-book)
- Also useful: roadmap.sh AI Engineer roadmap topic nodes include "AI vs AGI," common terminology, training, inference, embeddings, vector DBs, RAG, agents and safety. — [roadmap.sh PDF](https://roadmap.sh/pdfs/roadmaps/ai-engineer.pdf); [roadmap.sh/ai-engineer](https://roadmap.sh/ai-engineer)

**Group 2: Model and data foundations**
- BEST (concepts, phone-first): 3Blue1Brown *Neural Networks* series. https://www.3blue1brown.com/topics/neural-networks. Video plus text adaptations on the site. Chapters 1-4 cover neurons, gradient descent and backprop. The transformer and attention chapters ("Attention in transformers, step-by-step", Ch. 6, Apr 7 2024, about 26 min) and "Large Language Models explained briefly" (Nov 20 2024) cover the LLM end. Free. Why: it explains the mechanisms visually, so it suits a phone and matches the learner's visual-first goal. — [3Blue1Brown topic page](https://www.3blue1brown.com/topics/neural-networks); [attention lesson](https://www.3blue1brown.com/lessons/attention); [Simon Willison on the series, Apr 2024](https://simonwillison.net/2024/Apr/11/3blue1brown)
- BEST (classic ML: features, labels, loss, overfitting, data splits): Google *Machine Learning Crash Course* (refreshed). https://developers.google.com/machine-learning/crash-course. Text, interactive widgets and short videos. Modules: linear and logistic regression, classification, numerical and categorical data, "Datasets, Generalization, and Overfitting", neural networks, embeddings, "Intro to Large Language Models" (new; tokens through transformers), production ML, AutoML, fairness. Free [the page does not state a price; Google developer courses are free, unverified]. Time about 15 h [unverified]. — [Google MLCC page](https://developers.google.com/machine-learning/crash-course)
- BACKUP (hands-on, laptop): Karpathy *Neural Networks: Zero to Hero*. https://github.com/karpathy/nn-zero-to-hero. YouTube plus notebooks. It builds micrograd, then makemore, then GPT. Lecture 3 covers train/dev/test splits and under- and overfitting. Free. Repo last push 2024-08-18, so the material is frozen. That is fine for fundamentals. The lectures are code-along and multi-hour, so they are poor phone material. — [nn-zero-to-hero README](https://github.com/karpathy/nn-zero-to-hero); GitHub API
- BACKUP: fast.ai *Practical Deep Learning* and *fastbook*. Free notebooks and video. fastbook last push 2026-10-12. It is top-down and code-first. The Hugging Face course recommends fast.ai as a prerequisite. — GitHub API; [HF LLM Course ch1](https://huggingface.co/learn/llm-course/chapter1/1)
- Gap filler for "pretraining and next-token prediction": Sebastian Raschka *LLMs-from-scratch* repo (109.6k stars, pushed 2026-12-05). The code is free. The book is paid. — GitHub API
- Python, NumPy and pandas basics: no single source was verified this session (see Gaps).

**Group 3: Tokens and generation**
- BEST: Karpathy "Let's build the GPT Tokenizer" (video, about 2 h [unverified]) with its free text lecture notes in the minbpe repo. https://github.com/karpathy/minbpe (lecture.md). It covers BPE from raw bytes and why tokenization causes odd behavior in spelling, non-English text and arithmetic. A fast.ai post (Oct 2025) gives a text version of the video, which reads better on a phone. — [minbpe lecture.md](https://cdn.jsdelivr.net/gh/karpathy/minbpe@master/lecture.md); [fast.ai text guide, 2025-10-16](https://fast.ai/posts/2025-10-16-karpathy-tokenizers)
- BACKUP: Karpathy "Deep Dive into LLMs like ChatGPT" (Feb 2025, about 3.5 h [length unverified]). General-audience video covering tokenization, a vocabulary of about 100k tokens, and how token counts drive cost and context use. Free on YouTube. — [summary blog, Feb 2025](https://yigithanyigit.github.io/myblog/en/self-improvement/2025/02/05/Deep-Dive-into-LLMs-like-ChatGPT.html); [TDS write-up](https://towardsdatascience.com/this-is-how-llms-break-down-the-language/) (secondary sources; video not fetched)
- BACKUP: Google MLCC "Intro to LLMs" module (tokens to transformers). — [MLCC](https://developers.google.com/machine-learning/crash-course)
- Sampling parameters (temperature, top-k, top-p), streaming, latency and cost are best taught from provider docs: Anthropic Messages API docs and the OpenAI text-generation and streaming guides [URLs not fetched this session]. Anthropic Academy's "Building with the Claude API" also covers model parameters and streaming (see group 4).

**Group 4: Directing an LLM**
- BEST: Anthropic *Prompt Engineering Interactive Tutorial*. https://github.com/anthropics/prompt-eng-interactive-tutorial. Notebook (Jupyter, or a Google Sheets version that needs no code, which is the more phone-friendly option). 9 chapters plus appendix [chapter count unverified]. About 3-5 h [estimate]. Free content, but running the exercises needs API credits. 40.2k stars, last push 2026-08-28. — GitHub API; [MSU guide describing it and the Sheets version](https://aihub.msstate.edu/resources/anthropic-learning-resources.html)
- BEST structured course alternative: Anthropic Academy "Building with the Claude API" (Skilljar, also on Coursera). Reportedly 67 lessons, about 9 h. Covers prompt engineering (clear and direct, XML tags, examples), prompt evals, tool use and RAG. Free, needs an email signup. Needs Python and an API key for the exercises. Lesson count and hours come from a third-party listing. — [Anthropic Academy](https://anthropic.com/learn); [Skilljar course](https://anthropic.skilljar.com/claude-with-the-anthropic-api/287745); [Analytics Vidhya, Mar 2026](https://www.analyticsvidhya.com/blog/2026/03/free-anthropic-ai-courses-with-certificates/)
- BACKUP: OpenAI Cookbook (77.7k stars, pushed 2026-12-05). Free notebooks on structured outputs, function calling and so on. Better as a reference than a course. — GitHub API
- BACKUP: Microsoft GenAI for Beginners lessons 04 (prompt fundamentals), 05 (advanced prompts) and 11 (function calling), each with a video. — [repo README](https://github.com/microsoft/generative-ai-for-beginners)
- DeepLearning.AI short courses (for example "ChatGPT Prompt Engineering for Developers"): the videos are free, but **quizzes and labs need Pro** ($30/mo or about $270/yr per a draft pricing page; 7-day trial). — [DeepLearning.AI KB: Pro vs free](https://info.deeplearning.ai/knowledge-base/what-do-i-get-with-the-deeplearning.ai-pro-membership-that-i-dont-get-for-free); [pricing draft](https://deeplearning.ai/pricing-6-draft); [DataCamp comparison](https://datacamp.com/blog/datacamp-vs-deeplearningai-which-should-you-choose)

**Group 5: Choosing and calling models**
- BEST: Microsoft GenAI for Beginners lesson 02 (comparing LLMs) plus lesson 16 (open-source models and Hugging Face). Lessons 19-21 cover SLMs, Mistral and Meta models. Text and video. Free. — [repo README](https://github.com/microsoft/generative-ai-for-beginners)
- BACKUP: Anthropic Academy "Building with the Claude API" for request and response, auth, parameters and streaming with one SDK. — [Anthropic Academy](https://anthropic.com/learn)
- BACKUP: Hugging Face LLM Course Ch. 1-4 (pipeline(), using Hub models, encoder vs decoder). Free, "completely free and without ads", about 6-8 h per chapter-week. — [HF LLM Course ch1](https://huggingface.co/learn/llm-course/chapter1/1)
- For the OpenRouter, Ollama and LM Studio quickstarts, licensing, rate limits and retries, the right sources are the official docs (openrouter.ai/docs, docs.ollama.com, Hugging Face Inference Providers docs) [not fetched this session]. No single free course covering all of these was found.

**Group 6: Embeddings and vector search**
- BEST: Pinecone Learning Center. https://www.pinecone.io/learn/. Text articles. The "Faiss: The Missing Manual" series includes HNSW, which explains ANN as trees, hashes and graphs with HNSW in the graph family. Free, with no account needed. Caveat: some articles are old and vendor-authored. Pinecone's own indexing page says its current serverless product does **not** use HNSW (it uses RaBitQ, PQFS and IVF per slab), so the HNSW article teaches the algorithm, not Pinecone's internals. — [Pinecone HNSW article](https://www.pinecone.io/learn/series/faiss/hnsw/); [Pinecone indexing algorithms page](https://www.pinecone.io/learn/pinecone-indexing-algorithms/)
- BACKUP: Microsoft GenAI for Beginners lesson 08 ("Building Search Apps / Vector Databases": embeddings search). — [repo README](https://github.com/microsoft/generative-ai-for-beginners)
- BACKUP: LLM Zoomcamp vector search module (2026 cohort uses Qdrant). — [DataTalks curriculum](https://datatalks.club/docs/courses/llm-zoomcamp/curriculum/); [What's New](https://datatalks.club/docs/courses/llm-zoomcamp/whats-new/)
- Google MLCC Embeddings module for intuition. — [MLCC](https://developers.google.com/machine-learning/crash-course)

**Group 7: RAG**
- BEST: DataTalksClub *LLM Zoomcamp* (2026 edition). https://github.com/DataTalksClub/llm-zoomcamp. YouTube video plus GitHub notebooks. 10 weeks. Free (self-paced anytime; the cohort started June 8, 2026 with graded homework and a certificate). Expect about $1-5 in API credits. 2026 modules: agentic RAG (keyword search, then function calling), vector search (Qdrant), evaluation of retrieval and answers, monitoring with Arize Phoenix, plus a dlt workshop. It covers hybrid search and reranking. The open-source LLM and orchestration modules were dropped in 2026. Last push 2026-11-26. Why: current, free and hands-on, and it separates retrieval from answer quality. Prerequisites: Python, CLI and basic Docker, so the hands-on parts are laptop work, though the videos are watchable on a phone. — [repo README](https://github.com/DataTalksClub/llm-zoomcamp); [curriculum](https://datatalks.club/docs/courses/llm-zoomcamp/curriculum/); [What's New](https://datatalks.club/docs/courses/llm-zoomcamp/whats-new/)
- BACKUP: Microsoft GenAI for Beginners lesson 15 (RAG and vector databases) plus 18 (fine-tuning) for the RAG vs fine-tuning comparison. — [repo README](https://github.com/microsoft/generative-ai-for-beginners)
- BACKUP: NirDiamant/RAG_Techniques (30.7k stars, pushed 2026-11-02). A notebook catalog of chunking, reranking and similar techniques. Use it as a reference after the basics, not as an entry point. — GitHub API
- Pinecone Learn also has RAG and reranking articles [not individually verified].

### Inferences
- For a phone-first learner, the best concept-level picks are 3Blue1Brown, Google MLCC, the Microsoft lesson READMEs and videos, and Pinecone articles. The hands-on picks (Karpathy, LLM Zoomcamp, Anthropic notebooks) need a laptop and usually small API spend. This supports the repo plan: use these sources to verify concepts, and build the phone lessons from them.
- The curriculum asks for one provider in worked examples. Anthropic's free tutorial plus Academy course is the most complete single-provider path for groups 3-5. Changing to OpenAI would shift the backbone to the Cookbook and OpenAI docs, which are less course-like.

### Gaps
- I did not verify a single best free Python, NumPy and pandas primer for phone study. Candidates to check: Kaggle Learn micro-courses (Python, Pandas, Intro to ML) and the scikit-learn official tutorial.
- I did not fetch exact time estimates for Google MLCC, Karpathy's tokenizer video or the Anthropic tutorial.
- I did not fetch the official docs for OpenRouter, Ollama, LM Studio or HF Inference Providers, or the Anthropic and OpenAI sampling and streaming pages. Their currency is assumed (living docs), not verified.
- I could not confirm whether roadmap.sh's AI Tutor feature is free or limited, or whether each node links free resources. The page fetch did not render the roadmap nodes.

## Which free resources are outdated (pre-2024 APIs and so on) and should be avoided or flagged?

### Takeaway
The main flags: anthropics/courses is **archived** and built on Claude 3 Haiku. Karpathy's Zero to Hero is frozen at 2024 (fine for fundamentals). DeepLearning.AI short courses now paywall their quizzes and labs, and the older ones target pre-2024 APIs. The swyx essay and some Pinecone articles are useful but dated.

### Cited Findings
- `anthropics/courses` (API fundamentals, real-world prompting, prompt evals, tool use) is **archived** as of 2026-08-28, and its README says the courses "favor ... Claude 3 Haiku." Flag it. Prefer Anthropic Academy (Skilljar) and the standalone prompt-eng-interactive-tutorial repo, which is not archived. — GitHub API 2026-12-05; [anthropics/courses README](https://github.com/anthropics/courses)
- `karpathy/nn-zero-to-hero`: last push 2024-08-18. The math and code are evergreen, but it does not track current models. — GitHub API
- `mlabonne/llm-course`: 85.5k stars, but last push 2026-02-05, about 10 months stale. Check the tool sections before relying on them. — GitHub API
- Microsoft GenAI for Beginners: several videos lag the text. Lesson 17's video is labeled "earlier frameworks," and lessons 00, 19, 20 and 21 say "Video Coming Soon." The text is current (pushed 2026-12-05). Lesson 17 needs a Microsoft Foundry project and Entra ID sign-in, and the main lessons default to Azure OpenAI or OpenAI keys. — [repo README](https://github.com/microsoft/generative-ai-for-beginners)
- DeepLearning.AI: the free tier is now videos only. Quizzes and labs need Pro. Many 2023 short courses use the legacy OpenAI ChatCompletion-era code [unverified for specific courses]. — [DeepLearning.AI KB](https://info.deeplearning.ai/knowledge-base/what-do-i-get-with-the-deeplearning.ai-pro-membership-that-i-dont-get-for-free)
- The Hugging Face LLM Course cites "2022" in its citation block. It was renamed from the NLP Course and gained new chapters in April 2025 (fine-tuning, reasoning models), and the repo was pushed 2026-11-17. The early chapters are older NLP-era material (encoder models, classic tasks). — [HF ch1](https://huggingface.co/learn/llm-course/chapter1/1); [HF blog: llm-course](https://huggingface.co/blog/llm-course); GitHub API
- Pinecone's HNSW and Faiss series predate the current serverless architecture. Third-party pages claiming "Pinecone defaults to HNSW" contradict Pinecone's own docs. — [Pinecone indexing page](https://www.pinecone.io/learn/pinecone-indexing-algorithms/)
- swyx "Rise of the AI Engineer" dates from June 2023. Read it as framing, not as a tool guide. — [Latent Space wiki](https://latent.space/wiki/ai-engineer-e6301034/)
- LLM Zoomcamp's 2024 and 2025 cohort folders still sit in the repo with dropped modules (open-source LLMs, orchestration, Grafana). Point the learner at the 2026 folder. — [What's New](https://datatalks.club/docs/courses/llm-zoomcamp/whats-new/)
- Coursera "LLMs with Hugging Face" by Pragmatic AI Labs is a separate product, not the free HF course. Avoid confusing the two. — [Coursera listing](https://www.coursera.org/de-DE/learn/llms-hugging-face)

### Inferences
- A good rule for flagging: a repo whose last push is more than 12 months old, or that is archived, or that pins a pre-2024 model name or API style, gets a "verify before use" tag in the lesson's source metadata. That fits AGENTS.md's requirement to track source, review date and version.

### Gaps
- I did not audit individual DeepLearning.AI or OpenAI Cookbook notebooks for deprecated API calls such as Chat Completions vs Responses.

## Is there one backbone curriculum that covers most of groups 1-7?

### Takeaway
No free resource covers all of groups 1-7 at the depth the curriculum wants. **Microsoft's Generative AI for Beginners** comes closest as a free, phone-readable backbone for groups 1 and 4-7, with a text lesson and a video for each topic. It has to be paired with 3Blue1Brown, Google MLCC and Karpathy for group 2 and tokenization (group 3), and with LLM Zoomcamp for deeper RAG. roadmap.sh is a good map but not a course. Chip Huyen's book is the best conceptual backbone, but it is paid. The Hugging Face courses are library-centric.

### Cited Findings
- Microsoft GenAI for Beginners: 21 lessons, each a written README plus video, with Python and TypeScript code. It maps to the curriculum as follows: 01-02 role and models (G1, G5), 04-05 prompting (G4), 06-07 text and chat apps (G3/G5), 08 vector search (G6), 11 function calling (G4), 15 RAG (G7), 16 open models and HF (G5), 18 fine-tuning. 124.9k stars, pushed 2026-12-05. It is weak on G2 math and on G3 sampling depth. — [repo README](https://github.com/microsoft/generative-ai-for-beginners); GitHub API
- roadmap.sh AI Engineer: a visual roadmap that covers LLMs, inference, training, embeddings, vector DBs, RAG, prompt engineering, agents, safety, AI vs AGI and token management. It is the 6th most starred project on GitHub (repo 373k stars). It has an "AI Tutor" feature with unclear limits. It is a checklist and map, not teaching content. — [roadmap.sh/ai-engineer](https://roadmap.sh/ai-engineer); [roadmap.sh PDF](https://roadmap.sh/pdfs/roadmaps/ai-engineer.pdf); GitHub API
- Chip Huyen *AI Engineering*: tool-agnostic fundamentals (evaluation, prompting, RAG, agents, fine-tuning, data, inference optimization). The book is paid. The repo's summaries, study notes and resources list are free. — [aie-book README](https://github.com/chiphuyen/aie-book)
- Hugging Face Learn hosts 12 courses, including the LLM Course, Agents Course, a Context Course (context engineering for code agents) and a smol course (post-training). The LLM Course is Transformers-library-centric, needs good Python, and runs about 6-8 h per chapter. — [HF Learn](https://huggingface.co/learn); [HF ch1](https://huggingface.co/learn/llm-course/chapter1/1)
- LLM Zoomcamp covers G6-G7 deeply (plus function calling and evaluation) but assumes Python, Docker and CLI, and skips G1-G3 theory. — [repo README](https://github.com/DataTalksClub/llm-zoomcamp)
- mlabonne/llm-course (85.5k stars) is a link-curated roadmap ("LLM Fundamentals / Scientist / Engineer") [structure unverified this session], last pushed Feb 2026. — GitHub API

### Inferences
- Recommended stack for this learner: use roadmap.sh as the checklist, Microsoft GenAI for Beginners as the narrative backbone for G1 and G4-G7, 3Blue1Brown and Google MLCC for G2 concepts, Karpathy's tokenizer lecture for G3, Anthropic's tutorial and Academy for the one-provider worked examples in G3-G5, Pinecone Learn for G6, and LLM Zoomcamp 2026 for G7. Add the free Chip Huyen repo notes for "when a model helps" framing.
- Because no backbone is phone-native with quizzes and spaced review, the project's own app (AGENTS.md "first build") still fills a real gap. The external resources serve as primary sources and further reading, not as the study surface.

### Gaps
- I did not inspect the internals of the roadmap.sh nodes (per-node free links and AI Tutor quota) because the page did not render.
- I did not compare the Microsoft lessons' code for current API usage, such as the OpenAI Responses API vs Chat Completions.
