---
id: 12-model-and-data-foundations
group: 2
title: "Model and data foundations: from vectors to transformers"
status: draft
reviewed: 2026-12-06
sources:
  - name: 3Blue1Brown, Neural Networks series (incl. transformers and attention chapters)
    url: https://www.3blue1brown.com/topics/neural-networks
    version: attention chapter April 2024; LLM explainer Nov 2024
  - name: Google, Machine Learning Crash Course (refreshed edition)
    url: https://developers.google.com/machine-learning/crash-course
    version: checked 2026-12
  - name: Andrej Karpathy, Neural Networks Zero to Hero; "Deep Dive into LLMs like ChatGPT"
    url: https://karpathy.ai/zero-to-hero.html
    version: 2022–2025
  - name: Vaswani et al., "Attention Is All You Need"
    url: https://arxiv.org/abs/1706.03762
    version: NeurIPS 2017
  - name: Jay Alammar, "The Illustrated Transformer"
    url: https://jalammar.github.io/illustrated-transformer/
    version: classic explainer
  - name: scikit-learn user guide (model evaluation, cross-validation, common pitfalls/data leakage)
    url: https://scikit-learn.org/stable/common_pitfalls.html
    version: checked 2026-12
---

# Lesson 12: Model and data foundations

You don't need to open any link above. This lesson is the whole lesson.
The "under the hood" lesson: core machine-learning ideas (features, labels,
loss, gradient descent, overfitting, data leakage), then how neurons and
layers build up to **transformers, attention, pretraining and next-token
prediction**. AI engineers don't train frontier models, but interviews test
whether you understand these ideas clearly.

**Short on time (10 minutes)?** Read ideas 4–5, then close the lesson and explain out loud gradient descent as walking downhill, and how you'd spot and fix overfitting.

## Guide for NotebookLM (how to use this source)

Follow the course rules in source 00. For this lesson:
- **Video plan (12–15 min, or two videos: ML basics, then neural nets to
  transformers):** a hook ("How can 'predict the next word' produce
  something that writes code?"). Visuals: a **loss curve going downhill** for
  gradient descent (idea 4), **train vs validation curves splitting** for
  overfitting (idea 5), a **neuron as weighted sum + activation** (idea 8),
  and the **attention diagram** where "it" looks back at "the animal" (idea
  10). Use the 3Blue1Brown style of geometric intuition.
- **Quiz focus:** classification vs regression, choosing metrics, data
  splits and leakage, overfitting fixes, gradient descent intuition,
  attention, why transformers replaced RNNs, pretraining vs post-training.
  Include the code snippets.
- **Debate idea:** "Do LLMs 'understand', or just predict tokens?" Present it
  as framing, ending with the practical engineering view.
- **Customize text for Video:** *"Teach only lesson 12. Use geometric
  intuition: the downhill loss curve, the train/validation split, the neuron
  diagram and the attention arrows. No heavy maths. End with an interview
  recap."*

---

## 1. Python, NumPy, pandas, scikit-learn: just enough

**Plain English.** The everyday toolbox:
- **Python:** the language of AI engineering.
- **NumPy:** fast arrays and maths on vectors and matrices (embeddings are
  NumPy arrays).
- **pandas:** tables (DataFrames) for loading, cleaning and analysing data,
  such as eval results and logs.
- **scikit-learn:** classic ML models (logistic regression, random forests),
  data splitting, metrics.

**Code: what does this do?**

```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report

df = pd.read_csv("tickets.csv")                    # columns: length, has_refund_word, ..., label
X, y = df.drop(columns="label"), df["label"]       # features and labels
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42)
model = LogisticRegression(max_iter=1000).fit(X_train, y_train)
print(classification_report(y_test, model.predict(X_test)))
```

**Answer:** It loads a table of tickets, separates the **features** (inputs)
from the **label** (the answer to predict), and splits the data 80/20 into
training and test sets, keeping the label proportions equal (`stratify`).
It trains a logistic regression classifier on the training set only, then
prints precision, recall and F1 on the **unseen** test set.

---

## 2. Features, labels, vectors and dot products

**Plain English.**
- **Features:** the input information (ticket length, words used, customer
  tier). Models need them as **numbers**, often arranged as a **vector**.
- **Label (target):** what you want to predict ("billing" vs "bug", or a
  price).
- **Dot product:** multiply matching numbers and add them up: [1,2]·[3,4] =
  1×3 + 2×4 = 11. It's the basic operation of neural networks and of
  similarity search (lesson 04). A neuron computes a dot product between
  inputs and weights.
- **Matrix:** a grid of numbers. Multiplying a vector by a matrix applies
  many dot products at once, which is how a layer transforms its input.

**Check yourself.** You're predicting house prices from size, rooms and
location. What are the features and the label?

**Answer:** Features: size, rooms, location (encoded as numbers). Label:
price.

---

## 3. Classification vs regression, probabilities and metrics

**Plain English.**
- **Classification:** predict a **category** (spam / not spam; billing / bug /
  other). Models usually output **probabilities** for each class.
- **Regression:** predict a **number** (price, delivery time).

**Classification metrics (interview favourites):**
- **Accuracy:** the percentage correct. **Misleading with imbalanced classes:**
  if 99% of transactions are legit, "always legit" gets 99% accuracy and
  catches zero fraud.
- **Precision:** of the items flagged positive, how many really are? ("When we
  say fraud, are we right?")
- **Recall:** of the real positives, how many did we catch? ("How much fraud
  did we find?")
- **F1:** the balance (harmonic mean) of precision and recall.
- **Trade-off:** raising the decision threshold usually raises precision and
  lowers recall.

**Regression metrics:** MAE (average absolute error) and RMSE (penalises big
errors more).

**Worked example.** 100 real fraud cases; the model flags 80 transactions, of
which 60 are fraud. Precision = 60/80 = **75%**. Recall = 60/100 = **60%**.

**Check yourself.** For a cancer screening test, which matters more:
precision or recall?

**Answer:** Usually **recall**. Missing a real case is very costly, so you
accept more false alarms (lower precision) and confirm with follow-up tests.
For spam filtering, precision often matters more (don't hide real email).

---

## 4. Loss and gradient descent: how models learn

**Plain English.**
- A model has **parameters (weights)**: adjustable numbers.
- A **loss function** measures how wrong the predictions are (for example
  mean squared error for regression, **cross-entropy** for classification and
  for next-token prediction).
- **Training** means finding weights that make the loss small.
- **Gradient descent:** imagine standing on a foggy hill (the loss
  landscape) and wanting to reach the valley. Feel which way is downhill (the
  **gradient**), take a small step that way, and repeat. The step size is the
  **learning rate**: too big and you overshoot and bounce around; too small
  and you crawl.
- **Backpropagation:** the efficient algorithm that computes the gradient for
  every weight in a neural network, working backwards from the loss.
- **Stochastic / mini-batch** gradient descent: compute the gradient on small
  random batches of data instead of all of it. Faster, and the noise even
  helps. Optimizers like **Adam** adapt the step sizes.
- **Epoch:** one full pass over the training data.

**Code: what does this do?**

```python
import numpy as np
x = np.array([1, 2, 3, 4]); y = np.array([3, 5, 7, 9])   # true rule: y = 2x + 1
w, b, lr = 0.0, 0.0, 0.05
for step in range(500):
    pred = w * x + b
    loss = ((pred - y) ** 2).mean()                        # mean squared error
    dw = (2 * (pred - y) * x).mean(); db = (2 * (pred - y)).mean()  # gradients
    w, b = w - lr * dw, b - lr * db                        # step downhill
print(round(w, 2), round(b, 2), round(loss, 4))
```

**Answer:** It learns a line y = w·x + b with gradient descent. Each step
predicts, measures the mean squared error, computes the gradient for `w` and
`b`, and moves both a small step (learning rate 0.05) in the direction that
reduces the loss. After 500 steps it prints values close to w = 2 and b = 1,
with a loss near 0. It has discovered the rule from the data.

**Check yourself.** Training loss jumps around wildly and never settles.
Likely cause?

**Answer:** The learning rate is too high, so steps overshoot the valley.
Lower it (or use a schedule or an adaptive optimizer).

---

## 5. Generalization, overfitting, underfitting

**Plain English.** The goal isn't to do well on the training data. It's to do
well on **new, unseen data**: **generalization**.
- **Overfitting:** the model memorises the training data, noise included.
  Training performance is great, new-data performance poor. (Like memorising
  past exam answers instead of learning the subject.)
- **Underfitting:** the model is too simple to capture the pattern. Poor on
  both.

**Spot it with curves:** training loss keeps falling while **validation
loss starts rising**. That's overfitting.

**Fixes for overfitting:** more (or more varied) data, simpler models,
**regularization** (penalising large weights; dropout in neural nets), **early
stopping** (stop when validation loss stops improving), data augmentation.
**Fixes for underfitting:** a bigger model, better features, more training.

**Bias–variance** (classic term): high bias = underfitting, high variance =
overfitting.

**Check yourself.** 99% training accuracy, 70% test accuracy. Diagnosis and
two fixes?

**Answer:** Overfitting. Fixes: more training data or augmentation,
regularization or dropout, early stopping, or a simpler model.

---

## 6. Data splits and data leakage

**Plain English.**
- **Training set:** the model learns from it.
- **Validation set:** used to tune choices (hyperparameters, prompts, early
  stopping).
- **Test set:** touched **once at the end** for an honest estimate. If you
  tune on it, it stops being honest.
- **Cross-validation:** rotate which part is held out, for small datasets.

**Data leakage:** information from outside the training data (often from
the future, or from the answer itself) sneaks into the features. Results
look amazing in testing and fail in production.

**Classic leaks:**
- A feature that's only known *after* the outcome ("refund_issued" used to
  predict "will complain").
- **Duplicates or near-duplicates** across train and test (the same customer
  or document in both).
- **Time leakage:** randomly splitting time-series data so the model trains
  on the future. Split by time instead.
- **Preprocessing on all data** before splitting (for example scaling with
  statistics from the test set).
- **LLM version:** benchmark questions that appeared in a model's training
  data (contamination), or tuning prompts on your test set (lesson 06).

**Check yourself.** A churn model scores 98% in testing but fails in
production. One feature is "number of cancellation-page visits in the last
month". Problem?

**Answer:** Likely leakage. That feature may only be observed around the
moment of churn, so it isn't available early enough to be useful. Check
that every feature is available at prediction time, and split by time.

---

## 7. When classic ML beats an LLM

- **Structured, tabular data** (transactions, sensor readings): gradient
  boosted trees or logistic regression are often better, cheaper, faster and
  more explainable than LLMs.
- **High-volume, simple classification:** embeddings + a small classifier
  (lesson 04).
- **Strict latency or cost limits.**
- LLMs shine with **unstructured language**, **few or no labelled
  examples**, and **open-ended generation**.

**Check yourself.** Predict which invoices will be paid late from 30 numeric
fields and 2 million historical rows. LLM or classic ML?

**Answer:** Classic ML (for example gradient-boosted trees). It's tabular data
with lots of labels. It will be more accurate, far cheaper, and easier to
explain.

---

## 8. Neurons, layers and deep learning

**Plain English.**
- A **neuron** computes a **weighted sum** of its inputs (a dot product) plus a
  **bias**, then applies an **activation function** (like ReLU: negative →
  0). Without the activation, stacking layers would still be just one big
  linear function. The non-linearity lets networks learn complex patterns.
- A **layer** is many neurons side by side. A **deep** network stacks many
  layers. Early layers learn simple patterns, later layers combine them into
  complex ones.
- **Training** adjusts all the weights with gradient descent and
  backpropagation.

**Earlier architectures (briefly, for context):**
- **CNNs (convolutional neural networks):** slide small filters over images to
  detect edges → shapes → objects. They dominated computer vision.
- **RNNs / LSTMs (recurrent networks):** process sequences **one step at a
  time**, carrying a memory forward. They were used for text and speech.
  **Problems:** slow (no parallelism across positions), and they struggle with
  long-range dependencies (forgetting early words).

**Check yourself.** Why do neural networks need non-linear activation
functions?

**Answer:** Without them, any stack of layers collapses into a single linear
transformation, which can't model complex patterns. Non-linearity gives
depth its power.

---

## 9. Transformers: the architecture behind LLMs

**Plain English.** The **transformer** (Vaswani et al., 2017, "Attention Is
All You Need") replaced RNNs for language. Its key idea, **attention**, lets
every position look at every other relevant position **directly and in
parallel**.

**Why transformers won:**
- **Parallel training:** all positions are processed at once on GPUs, so
  models can train on enormous data.
- **Long-range connections:** any token can attend to any earlier token
  directly, with no step-by-step forgetting.
- **They scale:** bigger models with more data and compute kept getting
  better ("scaling laws").

**Decoder-only transformers:** most modern LLMs (GPT, Claude, Llama,
Gemini…) are **decoder-only**: they predict the next token, using **causal
masking** so each position can only attend to earlier positions (no peeking
at the future). Encoder models (like BERT) read the whole text in both
directions and are used for embeddings and classification.

**A transformer block** (repeated dozens of times): **self-attention** →
**feed-forward network** (per-token processing, where much of the "knowledge"
is thought to be stored), with **residual connections** and **normalization**
that keep training stable. **Positional information** is added so the model
knows word order (attention itself doesn't).

---

## 10. Attention, intuitively

**Plain English.** In "The animal didn't cross the street because **it** was
too tired", what does "it" refer to? Attention lets the representation of
"it" **look back** at all previous words and **pull in information mostly
from "animal"**.

**How (simplified):** each token produces three vectors:
- **Query (Q):** "what am I looking for?"
- **Key (K):** "what do I contain?"
- **Value (V):** "what information do I pass along?"

Each token's query is compared (dot product) with every earlier token's key,
giving scores. A **softmax** turns the scores into attention weights (summing
to 1), and the token's new representation is the **weighted sum of the
values**.

`Attention(Q, K, V) = softmax(Q·Kᵀ / √d) · V`

(the √d scaling keeps scores in a stable range.)

**Multi-head attention:** several attention "heads" run in parallel, each able
to focus on different relationships (grammar, references, topic).

**Cost:** standard attention compares every token with every other, so
compute grows with the **square of the sequence length**. That's one reason
long contexts are expensive, and why the **KV cache** (lesson 02) stores keys
and values of past tokens to avoid recomputing them.

**Code: what does this do?**

```python
import numpy as np

def attention(Q, K, V, causal=True):
    d = Q.shape[-1]
    scores = Q @ K.T / np.sqrt(d)                      # similarity of each query to each key
    if causal:
        scores += np.triu(np.full(scores.shape, -1e9), k=1)  # mask future positions
    w = np.exp(scores - scores.max(axis=-1, keepdims=True))
    w /= w.sum(axis=-1, keepdims=True)                 # softmax → attention weights
    return w @ V                                       # weighted mix of values
```

**Answer:** It implements scaled dot-product attention. It scores how well
each token's query matches each token's key, scaled by √d. With the causal
mask, it blocks each token from attending to later tokens (as in decoder-only
LLMs), turns the scores into weights with softmax, and returns each token's
new vector as a weighted average of the value vectors.

**Check yourself.** Why do decoder-only LLMs use a causal mask?

**Answer:** They're trained to predict the next token. If a position could see
future tokens, it could just copy the answer. The mask ensures each
prediction uses only earlier context, matching how generation works.

---

## 11. Pretraining, post-training and next-token prediction

**Plain English.**
- **Pretraining:** train on a massive amount of text (web, books, code) to
  predict the next token. The loss is cross-entropy on the true next token.
  To predict well, the model must absorb grammar, facts, reasoning patterns
  and coding conventions. The result is a **base model**: a powerful text
  completer, but not a helpful assistant.
- **Post-training** turns a base model into an assistant:
  - **Supervised fine-tuning (SFT / instruction tuning)** on example
    conversations showing ideal answers.
  - **Preference optimization:** **RLHF** (reinforcement learning from human
    feedback: humans rank answers, a reward model learns the preferences, and
    the model is optimized toward them), or simpler methods like **DPO**.
    Anthropic also uses **constitutional AI** (AI feedback guided by written
    principles).
  - **Reinforcement learning on verifiable tasks** (maths, code with tests)
    is a major driver of **reasoning models** (lesson 09).
- **Why it matters to engineers:** model behaviour (helpfulness, refusals,
  format habits) comes from post-training. Knowledge comes mostly from
  pretraining, frozen at a **knowledge cutoff**. Hence RAG for fresh facts.

**"Just predicting the next token" — the nuance.** The training objective is
simple, but doing it well across all human text requires building rich
internal representations. Interviewers like candidates who can hold both
views: mechanically it's next-token prediction; practically it yields broad
capabilities, *and* characteristic failures (hallucination, brittleness on
letter-level tasks, sensitivity to phrasing).

**Check yourself.** Why does a base model often continue your question with
more questions instead of answering it?

**Answer:** It was trained only to continue text plausibly, and lists of
questions often continue with more questions. Post-training (SFT +
preference tuning) teaches it to answer as an assistant.

---

## Boss fight

An interviewer says: "Explain to a smart non-technical executive how an LLM
works, then tell me one consequence of that design for how we build products."

**Strong answer:** "During training, the model read a huge amount of text and
practised predicting the next word, adjusting billions of internal settings
each time it was wrong, which is gradient descent. Its key ingredient,
attention, lets it look back at all the earlier words to decide what matters.
Then it was coached on example conversations and human feedback to become a
helpful assistant. One consequence: its knowledge is frozen at training time
and it produces plausible text, not verified facts. So for business use we
give it our current documents at question time (retrieval) and measure
accuracy with evaluations, rather than trusting it blindly."

---

## Interview practice (answer out loud)

**Q1. Explain overfitting and how you'd detect and prevent it.**

**Model answer:** "Overfitting is when a model learns the training data too
specifically, noise included, so it performs well on training data but poorly
on new data. I'd detect it by comparing training and validation performance:
a widening gap, or validation loss rising while training loss falls. Prevention
includes more or augmented data, regularization or dropout, early stopping,
simpler models, and honest data splits."

**Q2. What is data leakage? Give an example.**

**Model answer:** "Leakage is when information that wouldn't be available at
prediction time gets into training or evaluation, inflating results. Examples:
a feature recorded after the outcome, like 'refund issued' predicting
complaints; the same customer appearing in both train and test; random splits
on time-series data; or fitting preprocessing on the full dataset. For LLMs,
benchmark contamination or tuning prompts on the test set are the equivalent."

**Q3. Explain attention and why transformers replaced RNNs.**

**Model answer:** "Attention lets each token build its representation by
looking at all relevant earlier tokens directly. Each token has a query, key
and value. Query-key dot products, after a softmax, give weights for mixing
the values. Multiple heads capture different relationships. Transformers
replaced RNNs because RNNs process tokens sequentially, which is slow to train
and forgets long-range context, while transformers process all positions in
parallel with direct connections, so they scale to massive data and model
sizes."

**Q4. Precision vs recall: when do you prioritise each?**

**Model answer:** "Precision is how many flagged positives are correct; recall
is how many actual positives you catch. Prioritise recall when missing a case
is costly, like fraud or disease screening, and precision when false alarms
are costly, like blocking legitimate emails or payments. Tune the threshold to
the business cost of each error, and don't rely on accuracy with imbalanced
classes."

**Q5. What's the difference between pretraining and post-training?**

**Model answer:** "Pretraining is next-token prediction on huge text corpora,
which gives the model broad knowledge and skills. The result is a base model
that completes text. Post-training makes it a useful assistant: supervised
fine-tuning on ideal conversations, preference optimization like RLHF or DPO,
and reinforcement learning on verifiable tasks, which drives reasoning
models. Knowledge mainly comes from pretraining, with a cutoff date. Behaviour
mainly comes from post-training."

**Q6. Explain gradient descent simply.**

**Model answer:** "We measure how wrong the model is with a loss function,
compute the gradient, which tells us how changing each weight would change
the loss, and nudge all the weights a small step in the direction that
reduces it, repeating over many batches. The learning rate sets the step
size: too large and it diverges, too small and it's slow. Backpropagation is
how we compute those gradients efficiently in neural networks."
