# Routine: dispatcher

Agent: Ops (never Chief of Staff).
When: every 30 minutes, during the hours set by the owner.
Principle: crons watch, models act. Every step starts with a `gh` command and no model. A model wakes only if there is work.

## Instruction (self-contained)

For each project in `projects.md`:

1. **Circuit breaker.** If the registry says "paused", stop.
2. **Ready tickets.**
   - Personal project: `gh issue list --label "status: ready" --no-assignee`.
   - Team project: `gh issue list --assignee <owner> --label <team's ready label>` (see the profile).
   - Refuse a ticket with no "Acceptance criteria" section: tell Chief of Staff.
3. **Free slot.** At most one Junior Developer per code area, and the registry's total (2 to start).
4. **Claim.** Record the claim in the registry, then assign the ticket and set `status: in progress` (personal project).
5. **Start.**
   - No acceptance tests on the branch yet: Senior Developer, mission "tests", then Junior Developer.
   - Otherwise: Junior Developer, mission "implement".
6. **Failures.** One Junior Developer failure: Senior Developer, mission "takeover". Two failures: `status: blocked`, and Chief of Staff tells the owner. Three failures in a row across all projects: write "paused" in the registry, and Chief of Staff sends a "failed" message.
7. **Proof.** A PR with a deployed preview and no `proof` check: start the Reviewer.
8. **Feature done.** Every ticket of a parent issue merged and the smoke check green: tell Chief of Staff to send the final message.
9. **Limits.** Four hours at most per ticket. Model quota above the registry's short-window threshold: start nothing until the next window.
