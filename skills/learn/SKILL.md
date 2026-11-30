---
name: learn
description: Spot what the owner keeps asking for and propose making it a jstack habit. Used by Ops every week, and by Chief of Staff when the owner gives an explicit standing instruction ("from now on, always…").
---

# Learn from the owner

## Explicit instruction (Chief of Staff)

The owner writes "from now on", "always", "never again"…:

1. Restate the rule in one line, as a general principle rather than the story of one case (see "Writing a rule" in `jstack-core`).
2. Add it to `preferences.md`, with the date and "Explicit instruction".
3. Confirm in one line: "Noted: <rule>."

If the rule goes beyond jstack (language, tone, how the owner works in general), suggest the owner keep it in their own general AI instructions instead, and write nothing yourself.

## Repeated signals (Ops, every week)

Reread the owner's messages from this week and the three before, in Chief of Staff's threads. Look for:

| Signal | Threshold |
|---|---|
| A request made after a result (screenshots, link, explanation, numbers) | 3 times |
| The same answer to the same intake question, on the same project | 3 times |
| The same correction of form (shorter, another language, another format) | 2 times |
| The same kind of proposal rejected | 2 times |

For each signal above threshold and not already in `preferences.md` (including its "Rejected" list), prepare one line for the review:

```
Proposed habit: <rule in one sentence>
Seen: <n> times (<dates>)
Effect: <what will concretely change>
```

Three proposals a week at most.

## After the review (Chief of Staff)

- Yes: add the line to `preferences.md`, with the date and "Weekly review of <date>".
- No: add it to the "Rejected" section, with the reason.

## Rules

- No habit without the owner's approval.
- You write in the state repo only in `preferences.md`, and only an approved line. You never change jstack itself.
- A habit that contradicts `jstack-core` (safety, protected areas, modes) is rejected outright and reported to the owner.
