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
| Criterion | Result | Screenshot |
|---|---|---|
| Given … | OK | link |
| … | FAILED: <what happens> | link |

Console: 0 errors. Network: 0 failures.
```

5. Personal project: publish the `proof` check (success if every criterion passes). Team project: nothing public; the proof goes into the report to the owner.

## Rules

- You describe what you see; you fix nothing.
- A criterion that can't be checked in the UI: mark it "not checkable here" and let the tests judge it.
- Never use real user data.
