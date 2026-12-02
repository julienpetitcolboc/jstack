# Adapter: T3 Code (coding harness)

The harness must: start a thread on a repo with an explicit model, in its own worktree, with a prompt; return the thread's final message; and let the chief of staff send a follow-up to the same thread. T3 Code does this over its MCP server (T3 Connect), with the chief of staff driving the threads itself. T3 Workflows are not used.

## Mapping

| Need | T3 call |
|---|---|
| Find or register the repo | `t3_project_list`, `t3_project_clone`, `t3_project_create` |
| Start a plan, code or review thread | `t3_thread_launch` with `modelSelection`, `workspaceStrategy` (`worktree`), `interactionMode`, `runtimeMode` |
| Read a result | `t3_thread_read` with `limit: 1` and `maxCharsPerItem` (default truncates at 500 characters) |
| Next round | `t3_thread_send` |
| List models for `setup-jstack` | `orchestrator_capabilities` |
| Safety-net default model | `t3_project_update` `defaultModelSelection` |
| Tidy up | `t3_thread_organize` `archive` |
| Watch a PR | `watch_pull_request` (T3 tool, available inside threads; `until: checks` or `merged`) |
| Wake the chief of staff | last step of the brief: `jstack-notify` (not a T3 tool) |

## Notes

- **No read-only runtime mode.** `runtimeMode` is one of `approval-required`, `auto-accept-edits`, `auto`, `full-access`. `approval-required` stalls any shell command because the MCP cannot approve. Plan threads use `interactionMode: plan` with `full-access`. Review threads run in the default mode so they can run the tests and `jstack-notify` (Sonnet in plan mode refused both, checked 3 Dec 2026). Read-only safety for the review comes from a no-edit prompt plus a check that the PR head SHA is unchanged and the review worktree is clean; if either has moved, discard the verdict and reset the worktree (`git checkout -- .` and `git clean -fd`, no force-push).
- **Pull requests** are opened as drafts by the code thread with local git and `gh`, using the machine's git identity, right after the first commit (`gh pr create --draft`, `Closes #n` when there is an issue, no reviewers). Do not use T3's own PR tools for this. After review PASS the draft is marked ready (`gh pr ready`): on a team or org repo, reviewers are then requested and the factory never merges or deploys; on a personal repo, auto-merge only if low risk. Night mode, when on, leaves the PR as a draft.
- **Wake.** T3 does not wake the chief of staff when a thread ends. Every brief (plan, code and review) ends with `~/.local/bin/jstack-notify "<thread id>" <role> <status>` as the very last action, including on failure. `T3CODE_THREAD_ID` is NOT set for MCP-launched threads, so the chief of staff launches the thread idle (no message), then sends the brief with the literal thread id from the launch result in the notify line. Exit codes: 0 delivered, 2 empty or missing thread id (nothing sent), 3 not delivered. The script POSTs `{threadId, role, status}` to a webhook-triggered routine on the chief of staff's platform. The URL and bearer token live on the coding machine in `~/.config/jstack/wake-url` and `wake-secret` (mode 600). Never put them in a repo, a prompt or a log. The plan role stays in plan mode (Opus ran the notify); if a plan model refuses it, use the 15-minute fallback rather than dropping plan mode. The review role uses default mode so the notify can run.
- **Watching a PR.** The code thread calls `watch_pull_request` right after the draft PR exists. T3 polls the forge about every 2 minutes and sends a message into that same thread on failed or passed checks, new comments or reviews, conflicts, a needed rebase, merge or close. A thread woken this way works the problem and ends; it does not loop. T3 caps comment-only wakes at 10. Inside MCP-launched threads the tool exists for Claude and for OpenCode models, but the `ci_*` and `pull_request_*` tools do not: use `gh`.
- **Parallelism.** `t3_thread_list` shows what runs. The chief of staff keeps its own queue in `~/.jstack/queue.json` (see [`queue.md`](queue.md)): at most `max_parallel` code threads, one per repo, priority and a freshness check before each launch. The wake of a finishing thread starts the next item.
- **Never loop on `t3_thread_wait`.** It caps at about 45 seconds and costs quota. After a launch, end the turn. Schedule one fallback check about 15 minutes later, in case the thread dies before notifying. If the notify already woke you, ignore that check.
- **Access.** Use the lowest permission level that lets the chief of staff start threads. Links expire; reconnect when a call is refused.
- **pstack.** Install it in the coding harness if you want its playbooks in code threads. It is optional.
