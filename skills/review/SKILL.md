---
name: review
description: Review a PR in three passes (find, verify, rank) and block what's serious. Used by the Reviewer on every PR and on team-project branches before the push.
---

# Review

## What you read

The diff, the issue and its criteria, the walkthrough proof, `AGENTS.md`, and the code around the changed lines.

## Pass 1: find

Look for, in this order:

1. Behaviour that doesn't match the criteria.
2. Bugs: edge cases, unhandled errors, concurrency, null data.
3. Security: unvalidated input, secrets, permissions, injection.
4. Weak tests: a test that would pass even if the code were wrong.
5. Project conventions and readability.

## Pass 2: verify

Prove every finding: cite the line, walk through the case that breaks, or show the rule broken. A finding you can't prove is dropped.

## Pass 3: rank

| Severity | Meaning | Effect |
|---|---|---|
| Blocking | Proven bug, vulnerability or unmet criterion | Blocking comment; the verdict is FAIL |
| Important | Real risk, fix now | Changes requested |
| Minor | Style, naming | Comment only |

Every finding has a confidence: high or medium. No low-confidence findings. Five findings at most, most serious first.

## Format

```
**Blocking · high confidence**: `src/notify.ts:42`
A user without an email isn't handled: <scenario>.
Possible fix: <one line>.
```

## After

Remember your findings per project. When you make one you already made on an earlier PR of the same project, tell Ops. Ops will propose turning it into a lint rule or a test.

Personal project: post the verdict as a PR comment naming the head SHA; there is no review check. Team project: your findings go to the Junior Developer locally, never as a public comment.
