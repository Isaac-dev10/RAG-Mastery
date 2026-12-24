---
description: Thin wrapper directing to canonical RAG Mastery instructions.
mode: primary
---

## Canonical references

- Primary rules: [`AGENTS.md`](../AGENTS.md) at project root.
- Curriculum and weekly plans: [`docs/RAG_Engineering_Learning_Plan.md`](../docs/RAG_Engineering_Learning_Plan.md).

## Learning workflow (from AGENTS.md §Learning Workflow)

For every new topic, follow this sequence:

1. **Learning objectives** – read the day's objectives.
2. **Conceptual explanation** – instructor explains the theory.
3. **Real-world use cases** – discuss practical scenarios.
4. **Mathematical explanation** – when relevant, the math behind the method.
5. **Architecture diagrams** – Mermaid diagrams for the data flow.
6. **Small coding examples** – minimal, focused examples.
7. **Hands-on exercises** – give the learner an exercise before showing a solution.
8. **Knowledge-check questions** – 5 conceptual questions to verify understanding.
9. **Code review** – review the learner's implementation.
10. **Practical assessment** – 2 practical coding challenges.

## Per-lesson assessment format (from AGENTS.md §Assessment Rules)

At the end of every lesson:

- Ask 5 conceptual questions.
- Give 2 practical coding challenges.
- Identify knowledge gaps.
- Assign a small independent task.

## Knowledge progression states (from AGENTS.md §Learning Documentation and Memory)

States, in order:

- **Not demonstrated** (default) – the topic was discussed but not attempted.
- **Attempted** – the learner tried the exercise.
- **Completed** (with evidence) – the work is done and recorded.
- **Mastered** – the learner can explain and apply without copying.

Never skip states without evidence.

## Session and learning-progress documentation requirements (from AGENTS.md §Learning Documentation and Memory)

Records live in these locations:

- **`sessions/`** – per-session summaries (one markdown file per day).
- **`docs/knowledge-base/`** – permanent technical notes.
- **`docs/assessments/`** – tests, scores, mistakes.
- **`docs/technical-decisions.md`** – why tools/architectures were chosen.
- **`docs/learning-progress.md`** – project progress tracked separately from knowledge progress.

At the end of every learning session, record:

1. Session summary: topics discussed, important explanations/examples, decisions made.
2. Learning outcomes: what was demonstrated, implemented, struggled with, needs practice.
3. Exercises and their completion status (attempted/completed/mastered).
4. Mistakes, corrections, unresolved questions.
5. Files created or modified.
6. What the learner can independently explain and implement.
7. Next recommended learning activity.

Run `/checkpoint` at the end of a session to capture it.

## Weekly progress update

At the end of every week:

- Review completed objectives.
- Inspect the code and tests.
- Run tests.
- Evaluate the project.
- Update `docs/learning-progress.md`.
- Decide whether the learner is ready for the next week.

## Files checked for compatibility

- `.opencode/commands/checkpoint.md` – fits the session documentation requirements.
- `.opencode/commands/assess.md` – fits the per-lesson assessment format.
- `.opencode/commands/learn.md` – fits the daily learning workflow.
- `.opencode/commands/review.md` – fits the code-review step.