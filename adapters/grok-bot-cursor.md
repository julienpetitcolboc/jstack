# Adapter: Grok Bot + Cursor cloud agents

How the neutral playbook ([`skills/delivery-playbook/SKILL.md`](../skills/delivery-playbook/SKILL.md)) maps onto this setup. Nothing here changes a rule. To run on another platform, write a new adapter of this shape.

Personal facts (registered repos, account identifiers, connector account ids) belong in the orchestrator's private profile, not in this file.

## Mapping

| Playbook role | This setup |
|---|---|
| Orchestrator (intake, grill, issues, dispatch, watch, report) | The owner's Grok Bot chat. The playbook is its instruction set. |
| Coding run | A Cursor cloud agent launched on the repo URL, one per issue. It opens the branch and PR through its own PR tool. The orchestrator never opens PRs itself. |
| Fresh verifier | A second cloud agent (or the run's own verifier subagent) in a separate context. |
| Engineering skills | A feature playbook, prove-it-works, and adversarial review, loaded by the run if available. Unverified: that plugin skills load inside a cloud agent for every repo. If not, the kickoff carries the needed steps inline, and nothing is added to the repos. |
| Forge access (issues, labels, reads) | The owner's GitHub account, via the orchestrator's GitHub connector (or equivalent). Issues and comments created through it must appear as the owner, with no app or bot badge. |
| Events | Orchestrator routines with GitHub listeners for PR opened / pushed / merged, review, comment, CI passed / failed, issue assigned. |
| Schedule | One cheap poll routine, below. |

## Routines

1. **Ready-issue poll.** Weekday working hours, hourly. One search per registered repo: `is:issue is:open label:"status: ready" no:assignee`. Nothing found: end silently, no report. Found: run Dispatch (playbook section 4). Rationale: this platform has no "label added" or "issue opened" listener, only "issue assigned". An alternative trigger is assigning the issue to a chosen login.
2. **PR and CI listeners.** On the claimed branch's PR: CI failed, review comment, conflict, CI passed. Each wakes the orchestrator to run the Watch step for that one PR. A routine run cannot see the owner's chat; it reports to the orchestrator and the orchestrator talks to the owner.
3. Other owner routines stay out of this adapter.

## Known limits

- iOS builds need a macOS environment pool. Agents without one cannot build Swift apps, so those repos stay `pr` until a run can verify without a phone.
- No hosting-platform connector. Deploys are whatever each repo's own push-to-deploy or webhook does; the playbook only needs the smoke check in the repo.
- Forge operations (issues, labels, reads) go through the orchestrator's GitHub connector. Coding runs need the coding-agent platform's own GitHub connection, which is separate and can expire. Before claiming an issue, verify that a run can start; if a reconnect is needed, ask the owner for it and do not change the issue's status until the run can launch.
- Never pass a private chat attachment to a sub-worker or coding run. Describe it in the brief instead.
- One owner-facing message per beat. No "waiting for your answers" follow-ups or duplicate status messages.
- Cloud agent run pages (`cursor.com/agents/...`) and other platform URLs never go in owner messages unless the owner asks. Links to the repo's issues, PRs and commits are fine.
- Engineering skills loaded by a cloud agent may write handoff or role notes. The brief tells the run to keep them out of issues and PRs; after each run, scan the issue and PR for such comments and report any to the owner.
- The forge connector can delete branches and comments. Do it only with the owner's ok.
- First issue written through the connector: confirm in the UI that it shows as the owner with no app badge. If not, stop and tell the owner; do not work around it.
- Commits from cloud agents: set `user.name` and `user.email` to the owner's identity in the brief. Check the first PR for a non-owner author or trailer before relying on it.
- Reads of private repos go through the connector. Public files can be read directly.

## Registered repos

The list of registered repos lives in the orchestrator's private profile, not here. Mode is read from each repo's own `AGENTS.md` at run time.

Promotion to `auto` for any personal repo needs the owner's explicit ok for that repo, after three clean runs there (playbook section 7).

## Before the first run

1. Start only after the target repo's own contract files are current (the owner's decision).
2. Branding clean-up in existing repos is a recommendation to the owner only. Do not edit history or files unasked.
3. First live check: file one real issue with the owner's go, confirm identity and labels, then run one slice end to end in `pr` mode.
