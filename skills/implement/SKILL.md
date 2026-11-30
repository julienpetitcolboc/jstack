---
name: implement
description: Make a ticket's locked acceptance tests pass, then open the PR. Used by the Junior Developer, and by the Senior Developer when it takes a ticket over.
---

# Implement

Inspired by Matt Pocock's `tdd`, with acceptance tests already written by another agent.

## Steps

1. Read the ticket, `AGENTS.md` and the acceptance tests on the branch.
2. Run the tests: they must fail. If they already pass, stop and report it.
3. Write the smallest change that makes them pass. You may add your own unit tests.
4. Run everything locally: lint, typecheck, the full test suite, build.
5. Check the size: 400 lines at most, excluding tests. Above that, stop and report that the ticket must be split.
6. Commits in Conventional Commits.
7. Push and open the PR with the repo's template:
   - **Why**: the issue link and one sentence.
   - **What changes**: 3 to 6 lines.
   - **How to verify**: the commands, and a slot for the Reviewer's proof.
   - **Watch out for**: what a reviewer should look at.
8. Public personal project with auto-merge enabled on the repo (autopilot): enable auto-merge on the PR. Auto-merge off (draft): don't. Private personal project: don't merge; the `merge-gate` workflow does. Team project: leave the PR as a draft.

## Never

- Change, delete or disable an acceptance test or an existing test. If a test looks wrong, stop and explain why in the issue.
- Touch `AGENTS.md`, `.github/` or the test config.
- Add a dependency that isn't needed. Check that it really exists and is more than 14 days old.

## If you fail

Write in the issue what you tried and where it's stuck, in five lines, then stop. The dispatcher hands over to the Senior Developer. An infrastructure failure (network, runner) isn't a failure: retry up to twice.
