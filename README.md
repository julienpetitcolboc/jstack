# jstack

A thin, portable way to turn a one-sentence request into a pull request that is ready for review, or merged and deployed.

You talk to a chat agent. It reads the repo, plans with you in one message, files one issue, and hands the work to a coding agent. It comes back when the work is done or a question needs you.

## Three layers

1. **Interface:** the [`delivery-playbook`](skills/delivery-playbook/SKILL.md) skill. Read the repo, frame the change, file the issue, hand off, report in three lines.
2. **Work:** [pstack](https://github.com/cursor/plugins/tree/main/pstack)'s `poteto-mode` on the coding agent. It picks the playbook, opens the pull request, drives CI and review, and proves the change on the real surface.
3. **Trust:** the repo itself. `AGENTS.md`, CI, a review bot, a preview per pull request when possible, a dev server that runs without secrets.

## Adopt it

1. Install pstack in your coding agent and pick a model budget with `/setup-pstack`.
2. Load `skills/delivery-playbook` in your chat agent.
3. Add a short Development and Delivery section to each repo's `AGENTS.md` (example in the skill). No mode means pull requests only.
4. Pick an adapter for your tools.

## Adapters

- [`grok-bot-cursor.md`](adapters/grok-bot-cursor.md): Grok Bot with Cursor cloud agents and Projects.
- [`t3-code.md`](adapters/t3-code.md): T3 Code lead and child threads.
- [`openbot.md`](adapters/openbot.md): the capabilities any other chat agent needs.

The skill names no platform. An adapter maps its steps to tools and never changes a rule.

## License

MIT. See [LICENSE](LICENSE).
