# jstack

A thin, portable software factory. You give one sentence. A chat agent frames the work with you, runs a coding agent and a separate reviewer, opens the pull request in your name, and comes back when it is done or when it needs you.

Nothing here is a new tool. It chains existing ones: a chat agent as chief of staff, a coding harness (T3 Code), and method skills from Matt Pocock and pstack.

## How it works

```
request -> frame with you -> plan -> code -> review (max 3 rounds) -> PR -> report
```

1. **Frame.** The chief of staff talks with you in short spoken sentences, one question at a time, built for a phone or a voice call.
2. **Plan.** A smart model reads the repo and writes the implementation plan. Skipped for trivial changes.
3. **Code.** A cheap model implements the plan in its own worktree, runs the project's tests, and opens the PR with your git identity.
4. **Review.** A different model reviews the PR in a separate, read-only thread. PASS or FAIL with reasons. After 3 failed rounds it asks you.
5. **Ship.** Team repos: PR plus review request, never merged by the factory. Personal repos: merged only when the review passes and the change is low risk.
6. **Report.** Done or blocked, the PR link, one sentence.

Invisible by design: no bot or AI trace in commits, PRs or comments, and no GitHub Actions added to your repos.

## Skills

- [`chief-of-staff-factory`](skills/chief-of-staff-factory/SKILL.md): the whole loop.
- [`setup-jstack`](skills/setup-jstack/SKILL.md): shows the model roles, lists what your server offers, writes the config. Modeled on pstack's `/setup-pstack`.

## Models per role

Three roles, configured in `~/.jstack/models.conf`, one line each:

```
plan: claudeAgent claude-opus-5-5
code: opencode opencode-go/deepseek-v4.1-flash
review: claudeAgent claude-sonnet-5-5
```

Format: `<role>: <provider> <model> [option=value ...]`. These are the defaults when the file or a line is missing. Run `setup-jstack` to change them. Keep `review` on a Claude model: only Claude enforces plan mode, which is what makes the review read-only.

## Adopt it

1. Load both skills in your chat agent.
2. Connect the coding harness (see [`adapters/t3-code.md`](adapters/t3-code.md)).
3. Run `setup-jstack`, or keep the defaults.
4. In each repo's `AGENTS.md`, state the test command and the delivery mode (`personal` or `team`). No mode means `team`. The test command belongs to each repo; the factory never assumes one.

## Adapters

- [`chat-agent.md`](adapters/chat-agent.md): what a chat agent needs to be the chief of staff (Grok Bot, OpenBot, others).
- [`t3-code.md`](adapters/t3-code.md): what the coding harness must do, and how T3 Code does it.

The skills name no platform beyond T3's tool names, which an adapter can remap. An adapter never changes a rule.

## License

MIT. See [LICENSE](LICENSE).
