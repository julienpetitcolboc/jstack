---
name: learn
description: Spot what the owner keeps asking for and propose making it a habit. Used by Chief of Staff, when the owner gives a standing instruction ("from now on, always…") and at the end of every feature thread.
---

# Learn from the owner

## Explicit instruction (Chief of Staff)

The owner writes "from now on", "always", "never again"…:

1. Restate the rule in one line, as a general principle rather than the story of one case (see "Writing a rule" in `jstack-core`).
2. Remember it, with the date.
3. Confirm in one line: "Noted: <rule>."

If the rule goes beyond jstack (language, tone, how the owner works in general), suggest the owner keep it in their own general AI instructions instead, and write nothing yourself.

## Repeated signals (Chief of Staff, at the end of each feature)

Before closing a feature thread, look back at the owner's messages in it and update the counts you keep in memory. Look for:

| Signal | Threshold |
|---|---|
| A request made after a result (screenshots, link, explanation, numbers) | 3 times |
| The same answer to the same intake question, on the same project | 3 times |
| The same correction of form (shorter, another language, another format) | 2 times |
| The same kind of proposal rejected | 2 times |

For each signal above threshold, not already a habit and not already declined, prepare one line for the weekly review:

```
Proposed habit: <rule in one sentence>
Seen: <n> times (<dates>)
Effect: <what will concretely change>
```

Three proposals a week at most. This runs at the end of a thread you're already in, never as a separate routine.

## After the review

- Yes: remember the habit, with the date.
- No: remember that it was declined, with the reason, and never propose it again.

## Rules

- No habit without the owner's approval.
- Habits live in your memory only. You never change jstack itself.
- A habit that contradicts `jstack-core` (safety, protected areas, modes) is rejected outright and reported to the owner.
