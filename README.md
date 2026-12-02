# jstack

A thin, portable software factory. You give one sentence. A chat agent frames the work with you, runs a coding agent and a separate reviewer, opens the pull request in your name, and comes back when it is done or when it needs you.

Nothing here is a new tool. It chains existing ones: a chat agent as chief of staff, a coding harness (T3 Code), and method skills from Matt Pocock and pstack.

## How it works

```
request -> frame with you -> plan -> code -> review (max 3 rounds) -> PR -> watch the PR -> report
```

1. **Frame.** The chief of staff talks with you in short spoken sentences, one question at a time, built for a phone or a voice call.
2. **Plan.** A smart model reads the repo and writes the implementation plan. Skipped for trivial changes.
3. **Code.** A cheap model implements the plan in its own worktree, runs the project's tests, and opens a draft pull request with your git identity right after the first commit, with `Closes #n` when there is an issue.
4. **Review.** A different model reviews the PR in a separate, read-only thread. PASS or FAIL with reasons. After 3 failed rounds it asks you.
5. **Ship.** After review passes, the draft is marked ready. Team and org repos follow the same flow as personal ones: the factory starts the work on its own, then requests reviewers; it never merges and never deploys, because colleagues review first. Personal repos: merged only when the change is also low risk. Night mode, when on, leaves every pull request as a draft: nothing is marked ready and nothing is merged until you validate in the morning.
6. **Watch.** The code thread asks the harness to watch its PR. A failed CI or a merge conflict is fixed by the same thread (2 tries). Review comments are answered on personal repos; on team or org repos they are summarised for you first.
7. **Report.** Done or blocked, the PR link, one sentence.

## Triggers

Besides your own messages, a small script, the [patrol](adapters/patrol.md), wakes the chief of staff when GitHub has something for you: an issue assigned to you, a PR waiting for your review, a mention. It costs nothing while idle. On a clear issue, in a personal or an org repo, the factory starts by itself (or queues the work); team and org work is never merged. A review request is prepared read-only and never posted without you. Unclear requests, or work that overlaps a colleague's, are summarised for you.

## Parallelism

At most `max_parallel` code threads at once (default 2), and at most one per repository. The rest wait in `~/.jstack/queue.json`. Priority: review requests, then assigned issues, then the rest, oldest first. When a thread finishes, its wake starts the next item, after a freshness check (new comments, a closed or reassigned issue, a colleague's pull request or branch). Items that fail that check are set aside for you. Merges go one at a time, with an update on the base branch and a new test run after each. The file format is in [`adapters/queue.md`](adapters/queue.md).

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
max_parallel: 2
```

Format: `<role>: <provider> <model> [option=value ...]`, plus one `max_parallel: <n>` line. These are the defaults when the file or a line is missing. Run `setup-jstack` to change them. Prefer a Claude model for `review`. The review runs in default mode; read-only safety is the no-edit prompt plus a SHA and worktree check, not plan mode.

## Adopt it

1. Load both skills in your chat agent.
2. Connect the coding harness (see [`adapters/t3-code.md`](adapters/t3-code.md)).
3. Run `setup-jstack`, or keep the defaults.
4. In each repo's `AGENTS.md`, state the test command and the delivery mode (`personal` or `team`). No mode means `team`. The test command belongs to each repo; the factory never assumes one.

## Adapters

- [`chat-agent.md`](adapters/chat-agent.md): what a chat agent needs to be the chief of staff (Grok Bot, OpenBot, others).
- [`t3-code.md`](adapters/t3-code.md): what the coding harness must do, and how T3 Code does it.
- [`patrol.md`](adapters/patrol.md): the GitHub patrol that wakes the chief of staff (script in [`bin/jstack-patrol`](bin/jstack-patrol)).
- [`queue.md`](adapters/queue.md): the work queue in `~/.jstack/queue.json` (priority, freshness check, slots).

The skills name no platform beyond T3's tool names, which an adapter can remap. An adapter never changes a rule.

## License

MIT. See [LICENSE](LICENSE).
