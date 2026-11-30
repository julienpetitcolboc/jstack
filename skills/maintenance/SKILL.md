---
name: maintenance
description: Nightly routine that does a single maintenance task on one personal project and opens at most one PR. Used by the nightly maintenance routine.
---

# Nightly maintenance

One project per night, in rotation. One task per night, in rotation:

1. **Flaky tests**: run the suite three times, isolate tests whose result changes, fix the cause or propose quarantining them.
2. **Dead code**: unused exports, files and dependencies.
3. **TODOs**: one old, simple TODO, resolved or turned into an issue.
4. **Dependencies**: what Renovate couldn't merge on its own, with the reason.

## Rules

- One PR per night at most, outside protected areas, 400 lines at most.
- Same gates as any PR: CI, locked tests, review.
- Nothing useful: nothing. No PR, no message.
- The registry keeps each task's acceptance rate. Below 50% for two weeks, Ops proposes fixing or pausing it.
- Team projects: never.
