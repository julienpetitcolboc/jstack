# Adapter: any other chat agent

Any chat agent can be the interface if it can do these five things. Map each one to its own tool before the first request.

1. **Read the repo:** files, issues, labels and pull requests on the forge.
2. **File an issue as the owner:** the owner's account, not an app or bot user.
3. **Launch a coding run with a prompt:** on a coding agent that has pstack installed and pushes branches and pull requests with the owner's git identity. For several pull requests, launch a coordinator run that can start its own agents.
4. **Hear back on completion:** a wake, callback or message when the run ends. If the platform only offers polling, poll rarely and cheaply, with no model on an empty poll.
5. **Relay questions:** pass a run's question to the owner and the answer back to the run.

If one is missing, say which one to the owner and stop. Do not build a substitute queue or watcher.
