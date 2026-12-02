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

## Notes

- **No read-only runtime mode.** `runtimeMode` is one of `approval-required`, `auto-accept-edits`, `auto`, `full-access`. `approval-required` stalls any shell command because the MCP cannot approve. Plan and review threads use `interactionMode: plan` with `full-access`. Claude enforces plan mode, DeepSeek on OpenCode does not stop bash writes, hence the Claude default for review.
- **Pull requests** are opened by the code thread with local git and `gh`, using the machine's git identity. Do not use T3's own PR tools for this.
- **Never loop on `t3_thread_wait`.** It caps at about 45 seconds and costs quota. Prefer being woken.
- **Access.** Use the lowest permission level that lets the chief of staff start threads. Links expire; reconnect when a call is refused.
- **pstack.** Install it in the coding harness if you want its playbooks in code threads. It is optional.
