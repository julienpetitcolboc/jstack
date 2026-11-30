---
name: spec
description: Write a feature's spec in a GitHub parent issue, after the owner's ok on the recap. Used by Chief of Staff.
---

# Spec

A short spec with checkable criteria. Prose quality doesn't change defect rates; executable criteria do.

## Where

- Personal project: a parent issue, labels `type: feature` and `priority: …`.
- Team project: follow the team's issue template. If the team wouldn't expect an issue from the owner for this work, keep the spec in your memory and in the handoff, and work from the issue assigned to them.

## Content (one screen at most)

```
## Goal
One sentence: what the user will be able to do.

## Out of scope
- …

## Acceptance criteria
- [ ] Given …, when …, then …
- [ ] …

## Decisions
- What the owner answered, and what you settled yourself.

## Areas touched
- Code areas (front, API…) and any protected areas.
```

## Rules

- Every criterion is checkable by a test or by a walkthrough of the preview. Otherwise, rewrite it.
- No implementation detail, unless it was an explicit decision.
- No mention of jstack or of an agent.
