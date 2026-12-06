---
name: reflect
description: End-of-session review. Lists what went wrong or took too long, proposes the smallest edit to a skill, an agent or CLAUDE.md that would have prevented it, and waits for approval. Use at the end of a session or when asked to reflect.
---

# Reflect

1. Look back over this session. List what went wrong, what was redone, and what took longer than it should. Give the evidence for each: the failed check, the repeated instruction, the wasted step.
2. For each item, propose the smallest edit that would have prevented it. Name the file (`CLAUDE.md`, an agent in `.claude/agents/`, or a skill) and show the exact lines to add or change.
3. Skip anything with no evidence from this session. If nothing went wrong, say so and propose nothing.
4. Show the proposals and stop. Apply an edit only after Shane says yes to it.
5. Add one dated line to `docs/progress.md`, and add any new gotcha to `docs/known-issues.md`.
