# Delivery playbook

A platform-neutral process for turning a one-sentence change request into verified, shipped-or-reviewed work on a git repository.

You talk to an orchestrator. It plans with you, files issues on the repo, dispatches a disposable coding run per issue, watches the pull request and CI, and reports when the work is shipped or ready for review. Coding runs do the product work. The repo's own files (`AGENTS.md`, templates, labels, CI) are the contract. Issues and pull requests are the only state.

## Install

This is an [Agent Skill](https://agentskills.io). Copy the `skills/delivery-playbook` folder into your agent's skills directory (the path depends on the agent; many look under a user-level or project-level `skills/` folder). The skill's frontmatter tells the agent when to use it.

## Layout

```
README.md
LICENSE
skills/delivery-playbook/
  SKILL.md            process
  kickoff-brief.md    template for one coding run
  repo-contract.md    what the process reads from a repo
adapters/
  grok-bot-cursor.md  one example adapter
```

## Adapters

The skill names no vendor and no platform. Details such as which chat agent is the orchestrator, which tool starts coding runs, how the forge is authenticated, and how events and schedules are wired live only in an adapter file. An adapter must not change a rule in the playbook.

To run on a different platform, write a new adapter of the same shape and point the orchestrator at this skill. The file in `adapters/` is one example, not a requirement.

## License

MIT. See [LICENSE](LICENSE).
