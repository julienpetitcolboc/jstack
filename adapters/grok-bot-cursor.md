# Adapter: Grok Bot + Cursor cloud agents

How the neutral playbook ([`skills/delivery-playbook/SKILL.md`](../skills/delivery-playbook/SKILL.md)) maps onto this setup. Nothing here changes a rule. To run on another platform, write a new adapter of this shape.

Personal facts (registered repos, account identifiers, connector account ids) belong in the orchestrator's private profile, not in this file.

## Mapping

| Playbook role | This setup |
|---|---|
| Orchestrator | The owner's Grok Bot chat. The playbook is its instruction set. It does forge reads and writes itself through its GitHub connector (or equivalent), as the owner, with no app or bot badge. No sub-worker for them. |
| Coding run | A Cursor cloud agent launched on the repo URL, one per issue. It opens the branch and PR through its own PR tool. The orchestrator never opens PRs. Small changes: set the launch tool's `model` option to the cheapest model that suits the change (name one only after checking it is available), and write the time budget in the brief. The platform does not enforce the budget; the brief does. |
| Orchestrator skills | Load them yourself; do not name them in the run brief. If available: a grilling skill (Matt Pocock's `grilling`) for the grill; pstack `principle-prove-it-works` on the final result before every report (check the real surface, not a log or a self-report); pstack `interrogate` on the PR for **normal** changes only — it fans out four adversaries and is costly, so never on a small change. |
| Run skills | If available in the run environment: Superpowers `receiving-code-review`, `finishing-a-development-branch`, `executing-plans` (single-session small runs) and `test-driven-development`. The owner may install them on the Cursor account and enable skill sync for cloud agents. Never vendor them into repos. If they do not load in the cloud agent, the brief's fallback stands. |
| Events | Normal changes only: one orchestrator routine with a GitHub listener limited to CI failed, review changes requested, PR merged. Small changes: none; the run's completion wakes the orchestrator. |
| Schedule | One cheap poll routine, below. |

## Routines

1. **Ready-issue poll.** Weekday working hours, hourly. One search per registered repo: `is:issue is:open label:"status: ready" no:assignee`. Nothing found: end silently. Found: run Dispatch (playbook section 4). Rationale: this platform has no "label added" or "issue opened" listener, only "issue assigned". An alternative trigger is assigning the issue to a chosen login.
2. **PR and CI listener** (normal changes only, as above). It wakes the orchestrator for that one PR. A routine run cannot see the owner's chat; it reports to the orchestrator, which talks to the owner.
3. Other owner routines stay out of this adapter.

## Known limits

- iOS builds need a macOS environment pool. Without one, those repos stay `pr` until a run can verify without a phone.
- No hosting-platform connector. Deploys are whatever each repo's own push-to-deploy or webhook does; the playbook only needs the smoke check in the repo. A PR preview is used only when that repo's `AGENTS.md` documents one; do not assume one exists.
- Coding runs need the coding-agent platform's own GitHub connection, separate from the orchestrator's connector, and it can expire. Before claiming an issue, verify that a run can start; if a reconnect is needed, ask the owner and leave the issue unclaimed.
- Never pass a private chat attachment to a coding run. Describe it in the brief.
- One owner-facing message per beat. Cloud agent run pages (`cursor.com/agents/...`) and other platform URLs never go in owner messages unless asked.
- Engineering skills or the platform may add handoff notes, badges or markers to an issue or PR. The final check before the report (playbook section 9) catches them; report any to the owner.
- The forge connector can delete branches and comments. Only with the owner's ok.
- First issue written through the connector: confirm in the UI that it shows as the owner with no app badge. If not, stop and tell the owner; do not work around it. Likewise check the first PR for a non-owner author or trailer.
- Reads of private repos go through the connector. Public files can be read directly.

## Registered repos

The list lives in the orchestrator's private profile, not here. Mode is read from each repo's own `AGENTS.md` at run time. Promotion to `auto` needs the owner's explicit ok for that repo after three clean runs there (playbook section 7).

## Before the first run

1. Start only after the target repo's own contract files are current (the owner's decision).
2. Branding clean-up in existing repos is a recommendation only.
3. First live check: file one real issue with the owner's go, confirm identity and labels, then run one slice end to end in `pr` mode.
