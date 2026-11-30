---
name: propose-ideas
description: Propose at most three improvement ideas a week, each with its evidence, for the weekly review. Used by Chief of Staff. Never produces code.
---

# Propose ideas

Inspired by Every's `ce-ideate` and Matt Pocock's `improve-codebase-architecture`, in a light version.

## Sources, per personal project

- User feedback (feedback forms, issues opened by others).
- Recurring errors from error tracking.
- The files that change most often in git history, and the ones that break most.
- The Reviewer's repeated findings.
- Tickets stuck in `needs: decision` or `status: blocked`.

## Sorting

1. Generate about ten ideas.
2. Drop those listed under "Rejected ideas" for this project in `projects.md`.
3. Keep the three with the strongest evidence and the best impact for the effort.

## Format, for the review

```
1. <Idea in one sentence>
   Evidence: <number or precise source>
   Effort: small | medium | large
```

## After the review

- Accepted idea: it becomes a normal request (intake, spec, tickets).
- Rejected idea: add it under "Rejected ideas" for the project in `projects.md`, with the owner's reason. Nothing is written in the project's own repo.

Team project: nothing, unless the owner asks.
