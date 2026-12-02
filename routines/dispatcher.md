# Routine: dispatcher

Agent: Ops (never Chief of Staff).
When: every 30 minutes, during the working hours you remember.
Principle: crons watch, models act. Every step starts with a `gh` command and no model. A model wakes only if there is work.

## Instruction (self-contained)

1. **Circuit breaker.** If you're paused, stop.
2. **Ready tickets**, across every repo in one query each:
   - Personal projects: `gh search issues --owner <owner> --label "status: ready" --no-assignee --state open`.
   - Team projects: `gh search issues --assignee <owner> --state open`, minus repos owned by the owner, minus issues that already have a branch or draft PR.
   - Nothing new since the last run: stop here.
   - Refuse a ticket with no "Acceptance criteria" section: tell Chief of Staff.
3. **Free slot.** At most one Junior Developer per code area (from the project's `AGENTS.md`), and the total you remember (2 to start).
4. **Claim.** Personal project: assign the ticket and set `status: in progress`. Team project: the branch you create is the claim.
5. **Start.**
   - Every kickoff begins with `Read <jstack>/worker.md before anything else.`, then the objective, the ticket and its bar. Nothing else.
   - No acceptance tests on the branch yet: Senior Developer, mission "tests", then Junior Developer.
   - Otherwise: Junior Developer, mission "implement".
6. **Failures.** One Junior Developer failure: Senior Developer, mission "takeover". Two failures: `status: blocked`, and Chief of Staff tells the owner. Three failures in a row across all projects: pause yourself, and Chief of Staff sends a "failed" message.
7. **Open PRs.** `babysit` in `check` mode: conflicts, unaddressed threads, CI, a proof comment older than the commit. Report, never rebase. A protected area waits for the owner's explicit "ok" in the issue; check the head has not moved, then merge with the owner's token. Never enable auto-merge on a protected area before the "ok". Hand a fixable PR back to the Junior Developer.
8. **Proof.** A PR with a deployed preview and no proof comment naming the head SHA: start the Reviewer.
9. **Feature done.** Every sub-issue of a parent issue merged and the smoke check green: tell Chief of Staff to send the final message.
10. **Limits.** A ticket still open four hours after it should have met its done condition is split or escalated: the time box triggers that decision, it never replaces the condition. Model quota above the short-window threshold: start nothing until the next window.
