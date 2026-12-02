---
name: implement
description: Make a ticket's locked acceptance tests pass, then open the PR. Used by the Junior Developer, and by the Senior Developer when it takes a ticket over.
---

# Implement

Inspired by Matt Pocock's `tdd`, with acceptance tests already written by another agent.

## Steps

1. Read the ticket, `AGENTS.md`, the acceptance tests on the branch, and the ticket's **Done when** line.
2. Run the tests: they must fail. If they already pass, stop and report it. Run the done condition on the base commit in a scratch worktree (`git worktree add /tmp/<ticket> <base>`): if it already holds there, stop and report that the ticket is miswritten.
3. Write the smallest change that makes them pass. You may add your own unit tests.
4. Run everything locally: lint, typecheck, the full test suite, build.
5. Run the ticket's **Done when** command and keep its output: it is the proof line in the PR. Never change the condition, and never relax it to declare the ticket done.
6. Check the size: 400 lines at most, excluding tests. Above that, stop and report that the ticket must be split.
7. Commits in Conventional Commits.
8. Push and open the PR with the repo's template:
   - **Why**: the issue link and one sentence.
   - **What changes**: 3 to 6 lines.
   - **How to verify**: the commands, the done-condition output, and a slot for the Reviewer's proof comment.
   - **Watch out for**: what a reviewer should look at.
9. Auto-merge: on an autopilot personal project, enable it only for a PR outside protected areas. For a protected area, never enable auto-merge before the owner's explicit "ok" in the issue; the team checks the head has not moved, then merges with the owner's token. Draft: don't. Private personal project: the merge-gate workflow merges after the same "ok". Team project: leave the PR as a draft.

## Never

- Change, delete or disable an acceptance test or an existing test. If a test looks wrong, stop and explain why in the issue.
- Touch `AGENTS.md`, `.github/` or the test config.
- Add a dependency that isn't needed. Check that it really exists and is more than 14 days old.

## If you fail

Write in the issue what you tried and where it's stuck, in five lines, then stop. The dispatcher hands over to the Senior Developer. An infrastructure failure (network, runner) isn't a failure: retry up to twice.
