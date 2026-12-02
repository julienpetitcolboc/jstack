# Adapter: T3 Code

- **Interface:** any chat agent that reaches T3 Code, by its MCP server or the `t3` CLI (`t3 thread list`, `t3 thread start`, `t3 thread send <id> "…" --wait`, `t3 thread show <id>`). T3 Code itself can also be the interface.
- **Lead thread:** one thread per project. The interface talks only to it. It starts child threads for the work and collects their questions to ask the owner all at once.
- **One change:** the lead thread starts one child thread with the skill's prompt, written `/pstack:poteto-mode …` in Claude Code.
- **Several PRs:** the lead thread runs the prompt itself and delegates slices to child threads (`delegate_task`), waiting with `t3_thread_wait`.
- **PRs and CI:** the lead thread follows them with T3's own `watch_pull_request`. The interface does not watch.
- **pstack:** install it in each harness (`/plugin marketplace add cursor/plugins`, `/plugin install pstack@cursor-plugins` in Claude Code). Share one rule file across machines; only write what T3 cannot tell the agent.
- **GitHub:** threads push with the owner's git identity on that machine; the interface files the issue as the owner.
- **Access:** link machines over Tailscale HTTPS; pick the lowest access level that works; links expire after 30 days.
