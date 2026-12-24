# Week 01 · Day 01 — Embedding Fundamentals

**Date:** 2026-12-23  
**Status:** In progress — theory taught; exercises and knowledge check pending learner attempt  
**Agent:** `rag-instructor` (`.opencode/agents/rag-instructor.md`)

---

## 1. Learning Objectives

By the end of this session you should be able to:

- Explain what a vector is and why text can be represented as one.
- Describe what a high-dimensional vector space means intuitively.
- Distinguish word embeddings from sentence embeddings.
- Explain how embedding models learn semantic representations.
- Describe what embedding dimensions are (without needing to interpret them).
- Explain semantic similarity and its limitations.

---

## 2. Concepts Taught

### What is a vector?

A vector is an ordered list of numbers. Example: `[0.12, -0.45, 0.78]`.
In RAG, a vector represents the **meaning** of a piece of text — not its
exact words, but what the text is about.

### What is an embedding?

An embedding is a vector produced by a model for a text input.
Texts with similar meaning get vectors that are numerically close.
Texts with unrelated meaning get vectors that are far apart.

```
"How do I reset my password?"  →  [0.12, -0.45, 0.78, ...]   ← close
"I forgot my login credentials."→  [0.11, -0.43, 0.76, ...]   ←
"How do SQL indexes work?"      →  [-0.55, 0.22, -0.10, ...]   ← far
```

### High-dimensional vector space

Real embedding models produce vectors with hundreds of dimensions.
`all-MiniLM-L6-v2` (the model we use in Day 2) produces **384 dimensions**.

Each dimension is a learned feature. The model decided what it encodes —
you cannot read a single dimension and say "this means topic X".
Meaning is spread across all dimensions together.

Intuition: think of a 2D map where every sentence has a location.
Similar sentences cluster together. The model's space is 384D, not 2D,
but the clustering idea is the same.

### Word embeddings vs sentence embeddings

| Property | Word embeddings (Word2Vec, GloVe) | Sentence embeddings (SBERT, MiniLM) |
|---|---|---|
| Input unit | One word | Whole sentence or passage |
| Context-aware | No — same vector regardless of context | Yes — same word in two sentences can differ |
| Good for search? | Weak — ignores sentence structure | Yes — captures full meaning |
| Example model | Word2Vec | `all-MiniLM-L6-v2` |

For RAG, always use **sentence or passage embeddings**.

### How models learn representations

Embedding models are trained on large text corpora using contrastive
learning. The training signal is: pairs of sentences that mean the same
thing should be close; pairs that mean different things should be far.

The model learns to encode meaning into the vector during training.
You do not hand-code the rules — the model discovers them.

### Semantic similarity and its limitations

Semantic similarity is a numerical score (usually 0–1) between two vectors.
High score = likely related meaning.

**Known failure modes:**

1. **Opposites are close.** "The system is secure" and "The system is not
   secure" may score high because they share the same topic words.
2. **Paraphrase ≠ correct.** A wrong answer stated confidently can be
   semantically close to a correct question.
3. **Domain mismatch.** A model trained on Wikipedia may score poorly on
   medical or legal text.
4. **Same words, different meaning (keyword trap).** "Java streams
   performance" (JVM) vs "Java streams in the rainforest" (geography) —
   keyword search would score both equally; a good embedding model
   separates them.
5. **Document and query must use the same model.** Mixing models breaks
   the vector space.

---

## 3. Architecture — Indexing and Query Flow

```mermaid
flowchart LR
    subgraph Indexing
        D[Documents] --> T1[Tokenizer]
        T1 --> E1[Embedding Model]
        E1 --> VS[Vector Store]
    end

    subgraph Query
        Q[User Query] --> T2[Same Tokenizer]
        T2 --> E2[Same Model]
        E2 --> SIM[Similarity Search]
        SIM --> VS
        VS --> TOPK[Top-K Results]
    end
```

Both indexing and querying **must use the exact same model**.
Using different models produces vectors in different spaces —
similarity scores are meaningless.

---

## 4. Exercises (to be completed before Day 2)

Work in `C:\Users\dev10\Desktop\RAG-Mastery\week-01\exercises\day-01-exercises.md`.

| # | Exercise | Status |
|---|---|---|
| 1 | Write 20 sentences (4 each: programming, databases, authentication, networking, AI) | ⬜ Not attempted |
| 2 | Predict which 5 pairs will be most similar and which 2 will be least similar (before running any model) | ⬜ Not attempted |
| 3 | Write 2 keyword-trap pairs — same keywords, different meaning — explain why keyword search fails | ⬜ Not attempted |
| 4 | Write an explanation of embeddings and semantic search in your own words, ≤150 words | ⬜ Not attempted |

---

## 5. Knowledge Check (5 questions — answer before Day 2)

Do not look up answers. Write them in your own words.

1. What does it mean for two vectors to be "close"? What property of the
   original texts does that closeness represent?

2. Why are sentence embeddings better than word embeddings for semantic
   search?

3. Name one scenario where semantic similarity gives a wrong result.
   Explain why it fails.

4. Why must the same model be used for both indexing documents and
   encoding queries?

5. A model produces 768-dimensional vectors. What does "768 dimensions"
   mean? Can you read one dimension and say "this encodes the topic of
   databases"?

---

## 6. Commands Available

Run these slash commands inside OpenCode or Kiro (agent: `rag-instructor`):

| Command | File | Purpose |
|---|---|---|
| `/learn` | `.opencode/commands/learn.md` | Start or continue the next structured lesson |
| `/assess` | `.opencode/commands/assess.md` | Formal knowledge and project assessment |
| `/review` | `.opencode/commands/review.md` | Code review as senior engineer |
| `/checkpoint` | `.opencode/commands/checkpoint.md` | Save session summary and update progress |

Agent definition: `.opencode/agents/rag-instructor.md`

---

## 7. Using the Agent

**In OpenCode:** The `rag-instructor` agent loads automatically when you open
this project because it is in `.opencode/agents/`. You can also select it
explicitly with:

```
/agent rag-instructor
```

**In Kiro (Kiro Crew dashboard):** Set the active project to
`C:\Users\dev10\Desktop\RAG-Mastery` and the `AGENTS.md` file at the root
is picked up automatically. The same commands work as plain slash commands.

**Running a command:**

```
/learn        ← teaches the next lesson from your current position
/checkpoint   ← saves everything discussed this session
/assess       ← formal test at end of a day or week
/review       ← code review after you submit an exercise
```

---

## 8. Session Metadata

| Field | Value |
|---|---|
| Model used | (auto — Kiro Crew) |
| Library versions | None installed yet (Day 2) |
| Code written | None — theory session |
| Files modified | `sessions/week-01/day-01.md` |
| Notebook reference | Google NotebookLM — `df77acd7-2f3a-47df-9a42-d8e9f3f7c466` |

---

## 9. Learning Outcomes

| Outcome | State |
|---|---|
| Explain embeddings and vector spaces in own words | ⬜ Not demonstrated (exercise 4 pending) |
| Describe high-dimensional spaces intuitively | ⬜ Not demonstrated |
| Distinguish word vs sentence embeddings | ⬜ Not demonstrated |
| Name at least one limitation of semantic similarity | ⬜ Not demonstrated |

---

## 10. Next Session

**Day 2 — Embedding Models and Tokenization**

Prerequisite: complete Day 1 exercises and answer the 5 knowledge-check
questions above. Do not advance just because the theory was read.

Lesson file: `C:\Users\dev10\Desktop\RAG-Mastery\week-01\lessons\day-02-embedding-models-and-tokenization.md`
