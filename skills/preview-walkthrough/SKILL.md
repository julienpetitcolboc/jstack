---
name: preview-walkthrough
description: Walk through a PR's preview like a user and publish the proof. Used by the Reviewer. Complements the external webapp-testing skill for the Playwright part.
---

# Preview walkthrough

An agent judging its own work always finds it good. So the proof comes from the Reviewer, not the Junior Developer.

## Steps

1. Get the PR's preview URL and the ticket's acceptance criteria.
2. With Playwright, for each criterion:
   - play a real user's path;
   - take a screenshot at the step that proves the criterion;
   - record console errors and failed network requests.
3. Also play the app's main flow, to catch an obvious regression.
4. Post a "Proof" comment on the PR:

```
## Proof
Commit: <sha> · Build: <preview build id or deployment sha> · Fixture: <test account or seeded data>

| Criterion | Result | Evidence |
|---|---|---|
| Given … | PASS | link |
| Given … | BLOCKED: preview returned 502 | — |

Console: 0 errors. Network: 0 failures.
```

5. Verdict: PASS only when every criterion is PASS. One BLOCKED and the walkthrough is BLOCKED; one FAILED and it fails. Personal project: post the proof as a PR comment tied to the head SHA; there is no proof check. Team project: nothing public; the proof goes into the report to the owner.

## Verdicts

- **PASS**: every criterion was played and observed.
- **FAILED**: a criterion was played and did not hold.
- **BLOCKED**: a precondition was missing — no preview, no test account, a selector that no longer exists, a criterion only a picture can confirm. BLOCKED is never PASS, and never inferred from a build, a log or an agent's completion message.

A text-only model never writes PASS for a visual criterion: it marks it BLOCKED (vision) and lets the DOM assertions and the tests decide.

## Rules

- You describe what you see; you fix nothing.
- A criterion that can't be checked in the UI: mark it "not checkable here" and let the tests judge it.
- Never use real user data.
