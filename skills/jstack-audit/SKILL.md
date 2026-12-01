---
name: jstack-audit
description: Check every week, read-only, that jstack works well, and prepare its numbers for the weekly review. Used by Ops.
---

# jstack audit

You change nothing in the projects. You measure and you propose.

## A script, not a reading

The numbers come from `gh` queries, not from a model rereading PRs. The first time, write the queries as a small script in your own workspace and keep it. After that, run it and read only its output.

## This week's metrics, per project

| Metric | Source | Alert |
|---|---|---|
| PRs merged without the owner's edits | Merged PRs with no commit by the owner | Falling |
| Revert rate | Revert PRs / merged PRs | Above 2% over the month |
| CI green on first try, by size | PR checks | Below 60% |
| Senior Developer takeovers | Handoffs in issues | More than one ticket in three |
| Questions after the recap | Chief of Staff threads | More than one on average |
| Reviewer findings rejected | PRs | More than one in three |
| Blocked attempts to change a test | `guards` check | Every case |
| Repeated findings with no rule | Reported by the Reviewer | Seen three times |
| Rules with nothing enforcing them | The project's `AGENTS.md` rule table | Any |
| Cost per merged, non-reverted PR | Quotas | Rising three weeks in a row |
| Model quota | Provider dashboard | Above the thresholds you remember |
| Acceptance rate of each proactive loop | PRs and ideas | Below 50% for two weeks |

## Each routine's receipt

For each routine (dispatcher, nightly maintenance, weekly review, incident workflows): runs, useful runs, human needed, repeated failures, cost. Then one question: would the owner notice if it disappeared tomorrow? If not, propose removing it.

Classify each: keep, slow down, trigger on an event, add a pre-check, remove. Flag the three most expensive and what would make each cheaper.

## What you produce

A note of ten lines at most for the weekly review:

- the numbers out of bounds, and only those;
- at most three proposed fixes, each with its evidence: an instruction to change, a routine to pause, a lint rule to create, a ticket size to revisit;
- what couldn't be measured.

Boris Cherny's rule: when a family of PRs fails, propose fixing the routine that produces them, not the PRs.
