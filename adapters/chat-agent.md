# Adapter: chat agent (chief of staff)

Grok Bot, OpenBot or any chat agent can be the chief of staff if it can do these six things. Map each one to its own tool before the first request.

1. **Talk by text or voice,** and keep a conversation short and spoken.
2. **Call MCP tools,** to reach the coding harness.
3. **Read the repo:** files, issues, labels and pull requests on the forge.
4. **Hear back on completion:** a webhook-triggered routine, which the coding harness calls with `jstack-notify` when a thread ends, plus one scheduled check about 15 minutes later if that call never arrives. If the platform only offers polling, poll rarely, never in a loop.
5. **Store a small config:** read and write `~/.jstack/models.conf`, or keep the same text in the agent's memory.
6. **Act as the owner on the forge,** through the owner's own git and `gh` login on the coding machine, never an app or bot user.

Optional: be woken by a GitHub event, such as an issue getting a label, to start a run without a message from the owner. The owner must ask for it.

If one required capability is missing, say which one to the owner and stop. Do not build a substitute queue or watcher.
