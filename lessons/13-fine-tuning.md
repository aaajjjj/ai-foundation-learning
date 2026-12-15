---
id: 13-fine-tuning
group: 13
title: "Fine-tuning"
status: draft
reviewed: 2026-12-06
sources:
  - name: Unsloth, "Fine-tuning LLMs Guide" (beginner-friendly)
    url: https://unsloth.ai/docs/get-started/fine-tuning-llms-guide
    version: checked 2026-12
  - name: Hugging Face LLM Course, chapter 11 (SFT with TRL, LoRA, evaluation)
    url: https://huggingface.co/learn/llm-course/chapter11/1
    version: checked 2026-12
  - name: Hu et al., "LoRA: Low-Rank Adaptation of Large Language Models"
    url: https://arxiv.org/abs/2106.09685
    version: ICLR 2022
  - name: Dettmers et al., "QLoRA: Efficient Finetuning of Quantized LLMs"
    url: https://arxiv.org/abs/2305.14314
    version: NeurIPS 2023
  - name: Rafailov et al., "Direct Preference Optimization"
    url: https://arxiv.org/abs/2305.18290
    version: NeurIPS 2023
  - name: OpenAI fine-tuning guide (supervised, preference, reinforcement fine-tuning)
    url: https://platform.openai.com/docs/guides/fine-tuning
    version: checked 2026-12
  - name: Chip Huyen, AI Engineering, chapters 7–8 (finetuning, dataset engineering), free notes in aie-book
    url: https://github.com/chiphuyen/aie-book
    version: repo checked 2026-12-05
---

# Lesson 13: Fine-tuning

You don't need to open any link above. This lesson is the whole lesson.
Fine-tuning **changes the model's weights** using your examples. This lesson
explains how that differs from prompting and retrieval, when it's worth it,
how LoRA and QLoRA make it cheap, how to build the dataset, and how to prove
it helped.

**Short on time (10 minutes)?** Read ideas 1–2, then close the lesson and explain out loud when you'd fine-tune vs use RAG vs prompt, with one example of each.

## Guide for NotebookLM (how to use this source)

Follow the course rules in source 00. For this lesson:
- **Video plan (8–10 min):** a hook ("Your prompt is 3,000 tokens of rules
  and examples, on every call. Could you bake that into the model
  instead?"). Visuals: the **three levers** (prompt → RAG → fine-tune) as a
  ladder (idea 1), the **LoRA picture**: a big frozen weight matrix plus two
  thin trainable matrices (idea 4), and the **baseline comparison bar chart**
  (idea 7).
- **Quiz focus:** when to fine-tune vs prompt vs RAG, LoRA/QLoRA, SFT vs
  preference tuning, dataset quality, held-out evaluation, overfitting and
  forgetting, cost. Include the code snippets.
- **Debate idea:** "Fine-tune a small model vs prompt a big model."
- **Customize text for Video:** *"Teach only lesson 13. Use the
  prompt → RAG → fine-tune ladder and the LoRA matrix picture. Stress 'RAG for
  knowledge, fine-tuning for behaviour' and 'always compare to a baseline'.
  End with an interview recap."*

---

## 1. Three ways to change model behaviour

| Lever | What changes | Good for | Cost to update |
|---|---|---|---|
| **Prompting** (instructions, few-shot examples) | Only the input | Most tasks; fast iteration | Seconds |
| **RAG** (retrieve current facts) | Only the input (adds knowledge per request) | Fresh or private **knowledge**, citations, permissions | Re-index documents |
| **Fine-tuning** | **The model's weights** | Consistent **behaviour**, style, format, narrow skills; smaller/cheaper models | Re-train (hours–days) + re-evaluate |

**The ladder:** try prompting first → add RAG for knowledge → fine-tune only
when evals show you can't reach the quality, cost or latency target
otherwise. They combine: a fine-tuned model can still use RAG.

**Key words**
- **Fine-tuning:** continuing to train a pretrained model on a smaller,
  task-specific dataset, updating some or all weights.
- **Base vs instruct model:** a base model just completes text; an instruct
  (chat) model is already post-trained to follow instructions (lesson 12).
  You usually fine-tune an instruct model.

**Check yourself.** Your company's product prices change weekly. Should you
fine-tune the model on the price list?

**Answer:** No. Fine-tuning is bad at storing changing facts: you'd re-train
weekly, it can still hallucinate prices, and you can't cite sources. Use RAG
or a pricing tool or API.

---

## 2. When fine-tuning is worth it

**Good reasons:**
- **Consistent format or style** that prompting can't nail reliably (a
  specific JSON structure, brand voice, a clinical note format).
- **A narrow, high-volume task** where a **smaller fine-tuned model** matches
  a big model's quality at a fraction of the cost and latency
  (**distillation**: a strong "teacher" model generates training outputs for
  a smaller "student").
- **Shorter prompts:** baking in long instructions or examples saves tokens
  on every call.
- **Specialised behaviour:** domain jargon, classification with many labels,
  better tool-calling patterns for your tools.
- **Self-hosting needs:** an open model fine-tuned to your task, running in
  your environment.

**Bad reasons:**
- "So it knows our documents." Use RAG.
- "Prompting didn't work," when no one built an eval set or tried better
  prompts or examples.
- No good training data, or no way to evaluate.

**Check yourself.** You classify 5M support tickets per month into 40
categories with a frontier model, and it costs too much. A good fine-tuning
case?

**Answer:** Yes. It's a narrow, high-volume task with clear labels. Fine-tune
a small model (or train an embeddings classifier) on labelled examples,
possibly generated or verified using the frontier model, then confirm on a
held-out set that it matches quality at much lower cost.

---

## 3. Types of fine-tuning

- **Supervised fine-tuning (SFT):** train on **input → ideal output** pairs
  (usually chat-format conversations). The most common kind.
- **Preference tuning:** train on **pairs of answers where one is preferred**.
  **DPO (Direct Preference Optimization)** does this directly without a
  separate reward model. RLHF uses a reward model plus reinforcement learning.
  Good for tone, helpfulness and "what good looks like" when it's hard to
  write a single ideal answer.
- **Reinforcement fine-tuning (RFT) / RL with verifiable rewards:** the model
  attempts tasks, and a **grader** scores the results (tests pass, answer
  correct). The model is reinforced toward high-scoring behaviour. Good for
  reasoning-heavy tasks with checkable answers. Some providers offer this as
  a hosted option.
- **Continued pretraining (domain adaptation):** more next-token training on
  raw domain text (legal, medical, code). Expensive; rarely needed by
  application teams.

**Full fine-tuning vs parameter-efficient fine-tuning (PEFT):**
- **Full:** update all weights. Needs lots of GPU memory and storage (a full
  copy per fine-tune). Usually unnecessary.
- **PEFT:** freeze the original weights and train a small number of extra
  parameters. **LoRA** is the standard (idea 4). It is cheaper, faster and
  needs less data.

---

## 4. LoRA and QLoRA: cheap fine-tuning

**Plain English.** **LoRA (Low-Rank Adaptation)** freezes the big weight
matrices and adds, next to some of them, **two thin matrices** whose product
is a small "correction". Only those thin matrices are trained.

```
Original weight W (frozen):   4096 × 4096 = ~16.8M numbers
LoRA adds B (4096 × r) and A (r × 4096), with rank r = 16:
   trainable = 4096×16 + 16×4096 = ~131K numbers   (≈ 0.8% of W)
New effective weight:  W + B·A
```

**Why it's great:**
- It trains **far fewer parameters**, so it needs much less GPU memory and
  time.
- The result is a small **adapter file** (megabytes, not gigabytes). You can
  keep many adapters for one base model and **swap or serve them together**
  (multi-LoRA serving, for example in vLLM).
- The adapter can be **merged** into the base weights for deployment.
- Quality is often close to full fine-tuning for typical tasks.

**QLoRA:** load the **frozen base model in 4-bit** (quantized, lesson 09), and
train LoRA adapters on top. The original paper fine-tuned a 65B model on a
single 48 GB GPU. Today small models can be fine-tuned on a free notebook GPU.

**Key hyperparameters:**
- **Rank r:** adapter capacity (common: 8–64). Higher can learn more, but can
  overfit.
- **Alpha:** scales the adapter's effect.
- **Target modules:** which layers get adapters (often the attention
  projections, sometimes all linear layers).
- **Learning rate, epochs, batch size:** too many epochs or too high a
  learning rate leads to overfitting.

**Code: what does this do?**

```python
from peft import LoraConfig, get_peft_model
from transformers import AutoModelForCausalLM, BitsAndBytesConfig

base = AutoModelForCausalLM.from_pretrained(
    "some-org/small-instruct-model",
    quantization_config=BitsAndBytesConfig(load_in_4bit=True))   # QLoRA: 4-bit frozen base
lora = LoraConfig(r=16, lora_alpha=32, lora_dropout=0.05,
                  target_modules=["q_proj", "k_proj", "v_proj", "o_proj"],
                  task_type="CAUSAL_LM")
model = get_peft_model(base, lora)
model.print_trainable_parameters()     # e.g. "trainable: 0.5% of all parameters"
```

**Answer:** It loads a small instruct model with its weights quantized to
4-bit and frozen, then attaches LoRA adapters (rank 16) to the attention
projection layers. Only those adapters will be trained. The last line
confirms that only a tiny fraction of parameters is trainable. Next you'd run
supervised training (for example with TRL's SFT trainer) on your dataset.

**Check yourself.** Why can one GPU server serve 20 different customers'
fine-tuned models with LoRA?

**Answer:** All the adapters share one base model in memory. Each customer's
adapter is small, and serving engines can apply the right adapter per
request. Twenty full fine-tunes would need twenty full model copies.

---

## 5. The dataset: quality beats quantity

**Plain English.** Your model becomes what your data shows it. Garbage
examples → garbage behaviour.

**Format:** usually **chat-style JSONL**, one example per line, with system,
user and assistant messages matching how you'll call the model in production.

```json
{"messages": [
  {"role": "system", "content": "You write discharge summaries in Acme Hospital format."},
  {"role": "user", "content": "<clinical notes ...>"},
  {"role": "assistant", "content": "DIAGNOSIS: ...\nTREATMENT: ...\nFOLLOW-UP: ..."}]}
```

**How much?** Often **hundreds to a few thousand high-quality examples** for
a narrow task with LoRA. Start small, measure, and add data where evals show
weaknesses.

**Dataset engineering checklist:**
- **Representative:** covers the real input distribution, including edge
  cases and "refuse / say I don't know" cases.
- **Correct and consistent:** expert-reviewed outputs, one consistent style.
- **Deduplicated:** and **no overlap with the eval set** (leakage, lesson 12).
- **Diverse:** varied phrasings, lengths and scenarios. Avoid near-copies.
- **Clean:** no PII unless necessary and permitted, no secrets, proper
  consent for production data.
- **Synthetic data / distillation:** a strong model can generate or improve
  examples. Review samples, filter for quality, and **check the provider's
  terms**, since some restrict using outputs to train competing models.
- **Versioned:** like code, so you can reproduce a model.

**Check yourself.** Your fine-tuned model writes in an inconsistent mix of two
styles. Likely cause?

**Answer:** Inconsistent training examples. Different annotators or sources
used different styles. Clean the dataset to one consistent target style.

---

## 6. Training pitfalls

- **Overfitting:** training loss keeps falling, validation loss rises, and the
  model parrots training examples. Fix with fewer epochs, early stopping, more
  or diverse data, or a lower rank or learning rate.
- **Catastrophic forgetting:** the model gets better at your task but worse at
  general abilities (following other instructions, safety behaviour). Fix
  with LoRA (it changes less), mixing in some general data, and testing
  general capabilities.
- **Format mismatch:** training with a different chat template or system
  prompt than production uses gives weird outputs. Match them exactly.
- **Data leakage** between train and eval gives fake great results.

**Check yourself.** After fine-tuning for medical summaries, the model starts
ignoring instructions that aren't about summaries. What happened, and how
do you detect it?

**Answer:** Catastrophic forgetting. The model narrowed toward the training
task. Detect it with a general-capability and instruction-following regression
set run alongside the task eval. Mitigate with LoRA, fewer epochs, or mixing
in general instruction data.

---

## 7. Evaluation: always keep a baseline

**Plain English.** A fine-tune is only worth it if it **beats the
alternatives** on a **held-out** eval set it never saw during training.

**Compare at least:**
1. **The base model with a good prompt** (and few-shot examples).
2. **The base model + RAG** (if knowledge is involved).
3. **A bigger model with a good prompt** (the quality ceiling).
4. **Your fine-tuned model.**

Measure **task quality** (lesson 06 graders), **general-capability
regression**, **safety** behaviour, **latency** and **cost per request**.

```
Task accuracy on 300 held-out examples (illustrative)
Big model + prompt        ███████████████████ 94%   $$$$  slow
Small model + prompt      █████████████       71%   $     fast
Small model fine-tuned    ██████████████████  92%   $     fast   ← wins on cost/latency
```

**Keep the baseline running.** Base models improve fast. A new general model
with a simple prompt may beat your fine-tune in six months. Re-run the
comparison when new models arrive, and be ready to drop the fine-tune.

**Check yourself.** Your fine-tuned model scores 95% on the examples you
trained on. Can you claim success?

**Answer:** No. Training-set performance says nothing about generalization.
Evaluate on a held-out set and compare against prompted baselines. Check
general-capability regressions too.

---

## 8. Where to fine-tune, and what it costs

**Options:**
- **Hosted fine-tuning APIs:** some providers and clouds (for example OpenAI's
  fine-tuning, and fine-tuning on AWS Bedrock, Google Vertex AI and various
  inference providers) let you upload data and get a fine-tuned endpoint.
  Easy, but limited control, and the model stays on their platform.
- **Open models yourself:** Hugging Face **TRL** + **PEFT**, **Unsloth** (fast,
  memory-efficient), Axolotl, on cloud GPUs or a free notebook GPU for small
  models. Full control, and self-hostable.

**Costs to count:**
- **Data:** expert time labelling and reviewing examples (often the biggest
  cost).
- **Training compute:** GPU hours, often modest with LoRA on small models.
- **Serving:** a fine-tuned model may need dedicated hosting (hosted
  fine-tunes are often priced higher per token).
- **Maintenance:** re-tuning when the base model updates, data drift,
  re-evaluation, and versioning adapters.

**Check yourself.** A team wants to fine-tune to save money. What total cost
comparison must they do?

**Answer:** The fine-tuned model's per-request cost plus training, data,
hosting and maintenance, vs the prompted model's per-request cost (with
caching and routing applied) at the expected volume. Then confirm the quality
is equal on held-out evals.

---

**Dataset exercise: what would you fix?** Four candidate training examples
for a ticket classifier:

| # | Ticket text | Label |
|---|---|---|
| 1 | "I was charged twice for my order" | billing |
| 2 | "I was charged twice for my order" | billing |
| 3 | "Charged two times this month??" | technical |
| 4 | "App crashes when I open settings" | technical |

**Answer:** #2 is an exact **duplicate** of #1. Remove it (duplicates
over-weight one pattern, and if one copy lands in the test set, the score is
inflated by leakage). #3 has an **inconsistent label**: it's a billing issue
labelled technical. Fix it, and check the labelling guideline so annotators
agree. Reserve some clean, *different* examples (like #4) for a held-out
test set *before* training, and keep them out of training.

---

## 9. A complete LoRA fine-tune, end to end

**Plain English.** Here's what a real (small) supervised fine-tuning run
looks like with Hugging Face TRL. Read it for the *steps*, not the exact API
(library details change).

**Code: what does this do?**

```python
from datasets import load_dataset
from peft import LoraConfig
from trl import SFTConfig, SFTTrainer

data = load_dataset("json", data_files="tickets_sft.jsonl")["train"]
split = data.train_test_split(test_size=0.1, seed=42)          # held-out validation set

trainer = SFTTrainer(
    model="some-org/small-instruct-model",
    train_dataset=split["train"],
    eval_dataset=split["test"],
    peft_config=LoraConfig(r=16, lora_alpha=32, target_modules="all-linear",
                           task_type="CAUSAL_LM"),
    args=SFTConfig(
        output_dir="out/ticket-classifier-v1",
        num_train_epochs=2,              # few epochs: avoid overfitting
        learning_rate=2e-4,
        per_device_train_batch_size=8,
        eval_strategy="steps", eval_steps=50,   # watch validation loss
        save_strategy="steps", save_steps=50,
        load_best_model_at_end=True,     # keep the checkpoint with the best validation loss
    ),
)
trainer.train()
trainer.save_model("out/ticket-classifier-v1/adapter")   # small LoRA adapter files
```

**Answer:** It loads a chat-format JSONL dataset and holds out 10% for
validation. It configures LoRA adapters on all linear layers of a small
instruct model, trains for 2 epochs while checking validation loss every 50
steps, keeps the checkpoint with the best validation loss (a form of early
stopping), and saves only the small adapter. **After this, you still need
the real evaluation**: a separate held-out *test* set scored with task
graders, compared against baselines (idea 7). Validation loss alone doesn't
prove the model is better at the task.

**The full workflow:**
1. Define the task and **baseline** (prompted models) on a test set.
2. Build and clean the dataset; split it into train, validation and test.
3. Train LoRA (start small: r = 8–16, 1–3 epochs).
4. Watch the training vs validation loss curves for overfitting.
5. Evaluate on the test set: task quality, general and safety regressions,
   latency, cost.
6. Compare with the baselines and decide whether to ship.
7. Deploy (idea 11), monitor, and keep the dataset and adapter versioned.

---

## 10. Distillation in practice

**Plain English.** **Distillation** = use a strong, expensive "teacher" model
to create training data for a small, cheap "student" model, so the student
learns to imitate the teacher on *your specific task*.

**Pipeline:**

```
real inputs (e.g. 20k tickets)
   → teacher model labels them (with a careful prompt, maybe reasoning)
   → FILTER: keep only high-quality outputs (automatic checks + human spot checks;
             discard disagreements or low-confidence cases)
   → fine-tune the student (LoRA SFT)
   → evaluate student vs teacher on a held-out, human-labelled test set
```

**Watch out for:**
- **Teacher errors become student errors.** Filtering and human review are
  essential.
- **Terms of service:** some providers restrict using their outputs to train
  competing models. Check before distilling.
- **Distribution coverage:** the student only learns what the inputs cover.
  Include edge cases.
- The student is usually **only good at the narrow task**. That's the point,
  but don't expect general abilities.

**Check yourself.** Your distilled student matches the teacher 97% of the
time on a test set the *teacher* labelled. Is the student 97% accurate?

**Answer:** Not necessarily. It's 97% *agreement with the teacher*, and the
teacher has its own error rate. Measure both against a **human-labelled**
test set.

---

## 11. Deploying and serving a fine-tuned model

**Options:**
- **Hosted fine-tune:** the provider gives you a model ID for your fine-tune.
  Easiest; check the pricing and data terms.
- **Merge the adapter** into the base weights, then serve it like any model
  (simple, but one full model copy per fine-tune).
- **Serve adapters dynamically:** one base model in GPU memory, many LoRA
  adapters loaded per request (for example vLLM's multi-LoRA support). Great
  for per-customer or per-task fine-tunes.

**Production practices:**
- **Version everything:** base model version + dataset version + training
  config + adapter = one reproducible release.
- **Same chat template and system prompt** in serving as in training.
- **Roll out gradually:** shadow mode or canary vs the current model, then an A/B
  test on business metrics (lesson 06).
- **Rollback plan:** keep the previous model or prompt version ready.
- **Monitor drift:** inputs change over time (new products, new slang). Collect
  failures and periodically refresh the dataset and re-train.
- **Re-check baselines when new base models launch.** A newer general model
  with a good prompt may now beat your fine-tune.

**Check yourself.** A SaaS company wants a custom fine-tuned model for each of
its 200 enterprise customers. How do you serve that affordably?

**Answer:** Train a LoRA adapter per customer on one shared base model, and
serve them with multi-LoRA support, so one GPU deployment handles many
adapters. Track each customer's adapter version and evals separately, and
isolate their training data.

---

## 12. Decision checklist: should we fine-tune?

Answer these in order. Stop at the first "no".
1. **Have we built an eval set** that measures the task? (If not, build it first.)
2. **Have we tried strong prompting** (clear instructions, few-shot examples,
   structured output) and a strong model? (If not, try that first.)
3. **Is the problem knowledge?** (Then use RAG or tools, not fine-tuning.)
4. **Is there a clear gap** in quality, format consistency, cost or latency
   that the evals show prompting can't close?
5. **Do we have (or can we create) hundreds+ of high-quality, consistent,
   permitted examples?**
6. **Does the total cost** (data + training + hosting + maintenance) beat the
   alternatives at our volume?
7. **Can we maintain it**: re-train, re-evaluate and version it over time?

All yes → fine-tune (usually LoRA SFT, maybe distillation). Otherwise, keep
the simpler approach.

**Check yourself.** A team wants to fine-tune because "the model doesn't know
our product names". Which checklist question stops them?

**Answer:** Question 3. That's a knowledge problem. Add a glossary to the
prompt, or retrieve product information. Fine-tuning won't reliably teach
facts, and it would go stale as products change.

---

## Boss fight

A healthcare customer wants an assistant that writes discharge summaries in
their exact format. It must also know their latest internal care guidelines,
which change monthly, and patient data must stay on their servers.

**Your plan:**
- **Guidelines (changing knowledge):** RAG over the guidelines, re-indexed
  monthly. **Not** fine-tuning.
- **Exact format (behaviour):** first try a strong prompt with examples on
  their self-hosted open model. If the format still isn't reliable, run **LoRA
  SFT** on ~1,000 expert-reviewed, de-identified example summaries.
- **Privacy:** self-host an open-weight model with a licence allowing
  commercial use, inside their environment. Training also happens on-prem or
  in their cloud.
- **Evaluation:** a held-out set of summaries graded by clinicians plus
  deterministic format checks. Compare prompt-only vs fine-tuned vs
  fine-tuned + RAG, plus a safety regression set and clinician sign-off
  before rollout.
- **Maintenance:** version the adapters and datasets, and re-evaluate when
  the base model is upgraded.

---

## Interview practice (answer out loud)

**Q1. How is fine-tuning different from prompting and RAG? When do you use
each?**

**Model answer:** "Prompting and RAG change only the input. Prompting gives
instructions and examples, and RAG injects current facts at request time.
Fine-tuning changes the weights by training on examples. I use prompting
first for almost everything, RAG for knowledge that's private, changing or
needs citations, and fine-tuning for consistent behaviour, format or style,
narrow high-volume tasks where a smaller fine-tuned model can replace a big
one, or when long prompts get too costly. RAG for knowledge, fine-tuning for
behaviour, and they combine."

**Q2. Explain LoRA and QLoRA.**

**Model answer:** "LoRA freezes the pretrained weights and learns a low-rank
update, two thin matrices whose product is added to selected weight matrices.
So you train well under 1% of the parameters and get a small adapter file you
can merge or swap. QLoRA loads the frozen base model in 4-bit precision and
trains LoRA adapters on top, cutting memory further so large models can be
fine-tuned on a single GPU, with quality usually close to full fine-tuning."

**Q3. How do you build a fine-tuning dataset?**

**Model answer:** "Collect representative real inputs, including edge cases
and refusal cases. Create correct, consistent target outputs, ideally
expert-reviewed, in the same chat format and system prompt as production.
Deduplicate, keep it fully separate from the eval set, remove PII unless it's
permitted, and version it. Quality matters more than size: hundreds to a few
thousand great examples often suffice with LoRA. Synthetic or distilled data
can help, if reviewed and allowed by the provider's terms."

**Q4. How do you know a fine-tune was worth it?**

**Model answer:** "Evaluate on a held-out set against baselines: the base
model with a strong prompt, with RAG if relevant, and a larger model as the
ceiling. Measure task quality, general-capability and safety regressions,
latency and total cost including training, hosting and maintenance. If it
doesn't clearly win, keep the simpler approach. And re-check when new base
models come out."

**Q5. What can go wrong when fine-tuning?**

**Model answer:** "Overfitting to the training examples, catastrophic
forgetting of general abilities, mismatched chat templates between training
and serving, data leakage into the eval set, inconsistent training data
producing inconsistent behaviour, and safety behaviour degrading. Then
there's the maintenance burden when the base model changes. I mitigate with
LoRA, held-out and regression evals, early stopping, clean versioned data,
and a baseline comparison."

**Q6. SFT vs DPO vs reinforcement fine-tuning?**

**Model answer:** "SFT trains on input and ideal-output pairs, which is best
when you can write the correct answer. DPO trains on preferred versus rejected
answer pairs, useful when quality is easier to compare than to write, like
tone or helpfulness. Reinforcement fine-tuning lets the model try tasks and
rewards it based on a grader, like tests passing or answers matching. It's
best for reasoning tasks with verifiable outcomes."
