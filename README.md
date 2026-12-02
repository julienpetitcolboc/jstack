# jstack

**One sentence in. Merged and deployed out.**

jstack is a team of six AI agents for software projects. You write "add notifications to my-app". The team asks a few questions once, then plans, tests, codes, reviews, merges and deploys on its own. It comes back only to ask something it can't decide, or to show you the result.

It is a set of plain Markdown files (agent instructions, [SKILL.md](https://agentskills.io) skills, routines) and works with any agent engine that provides a handful of basics. It names no engine and no model, and adds no files or repos of its own: work lives in GitHub, project facts in each repo's `AGENTS.md`, and what's personal in your agents' memory.

> **Status: v0.2, in use.** Five personal projects at standard, the full cycle running daily since 30 November 2026. The shape is stable; the seams are still being tightened.

## What it feels like

```
You:   add notifications to my-app

Chief of Staff:
  my-app: notifications
  1. Channel: in-app only, or email too?
     → Recommended: in-app only. Email needs a sending service you don't have.
  2. Who gets notified when a comment is posted?
     → Recommended: the post's author only.
  Reply "ok to all" or correct by number.

You:   ok to all

        … silence while the team works …

Chief of Staff:
  Merged and deployed: notifications in my-app.
  https://my-app.example.com · 3 screenshots · 20-second video
  What you need to know: unread counts are computed on read, not stored…
```

## The team: six seats

| Seat | Agent | Job |
|---|---|---|
| Chief | **Chief of Staff** | The only agent you talk to. Asks, plans, reports. Never codes. No routines run on it. |
| Operations | **Ops** | Runs every routine: dispatching, board sweeps, babysitting open PRs, weekly audit, learning. Never does the work. |
| Quality | **Reviewer** | Reviews every PR and walks through the preview to produce proof, in its own context. Never fixes. |
| Specialist | **Senior Developer** | Writes the acceptance tests before any code; takes over after a failure. |
| Specialist | **Junior Developer** | Makes the locked tests pass on small tickets. |
| Specialist | **Project Bootstrapper** | Brings a repo up to standard; the only agent with your admin-scoped token, used behind your approval. |

Before adding a seat: does it need its own routines, credentials, context, or a channel to you? If not, it's a skill.

## How a request flows

1. **Intake.** At most five questions in one message, each with a recommended answer. Then a recap you approve.
2. **Spec and tickets.** A short spec with checkable criteria, sliced into vertical tickets of 400 lines at most. Each ticket carries one done condition an agent can check without asking you.
3. **Tests first.** The Senior Developer writes acceptance tests that must fail on the current code. CI locks them.
4. **Code.** The Junior Developer makes them pass without touching them, and runs the done condition. One failure and the Senior Developer takes over; two and you get one question.
5. **Proof and review.** The Reviewer walks through the preview, attaches screenshots, and reviews in three passes: find, verify, rank.
6. **Babysit, merge and deploy.** Ops babysits open PRs (conflicts, threads, CI), merges what is ready and watches the deploy. A conflict is reported, never rebased. Merge is automatic outside protected areas. A smoke check after deploy opens a revert on failure.
7. **Report.** The production link, screenshots, a short video and what you need to know.

You hear from jstack five ways only: the intake questions, one start line, a blocking question, an approval for a protected area, and the result.

## Safety comes from gates, not prompts

Agents skip instructions. They can't skip a failing check. So every rule that matters is enforced outside the model; some are machine gates, some are recorded decisions:

- branch protection on `main`, administrators included;
- `CODEOWNERS` on sensitive paths and on the agents' own rules (`AGENTS.md`, `.github/`, test config);
- a CI guard that fails if a PR changes an existing or locked test, or exceeds the size cap;
- a rule table in every project's `AGENTS.md`, pairing each rule with the lint, CI check or test that enforces it: a rule with nothing behind it is a wish, and the weekly audit counts it;
- a Reviewer verdict comment tied to the head SHA, and your explicit "ok" recorded in the issue before a protected-area merge;
- outside text (issues, comments, error messages) can only produce a proposal, never an action;
- agents run in a container, with no deploy tokens and no Docker socket.

The Reviewer verdict and the owner's "ok" are recorded decisions, not machine checks.

On private repos where your GitHub plan doesn't enforce protection, a `merge-gate` workflow is the only thing allowed to merge, and an audit of `main` reverts anything that bypasses it.

## Two modes

| | Your projects | Team projects |
|---|---|---|
| Conventions | A tool-neutral standard set up by the Project Bootstrapper | The team's, recorded read-only |
| Work taken | Tickets marked ready | Only issues assigned to you |
| PRs | Pushed with your personal token, commits in your name | Drafts in your name; you mark them ready, the team reviews, you merge |
| Merge | Automatic outside protected areas; a protected area waits for your explicit "ok" in the issue | Never by jstack |

> The GitHub App is gone: every GitHub action uses your personal token. That costs a machine-verifiable identity: the Reviewer's verdict and your protected-area approval are comments tied to a head SHA and an issue, checkable only through your account. Your account cannot approve its own PR; the team merges a protected area with your token after an explicit "ok".

jstack leaves no trace of itself in any repo: standard branch names, Conventional Commits, ordinary labels and templates.

## It also works without being asked

- **React**: outages, production errors, red CI on `main` and dependency updates become tickets or fixes.
- **Maintain**: one nightly task per project (flaky tests, dead code, old TODOs), at most one PR.
- **Propose**: at most three ideas a week, each with evidence, at the weekly review. Nothing is built without your yes.
- **Learn**: what you keep asking for becomes a habit Chief of Staff remembers, once you approve it.
- **Watch its own cost**: routines run on Ops, never on the agent you chat with; every run checks for changes before waking a model; every routine gets a weekly receipt, and routines you wouldn't miss get cut.

## Requirements

Any agent engine that provides:

1. Named agents, each with its own instructions, model, access and memory.
2. Skills in SKILL.md format, loaded when needed.
3. Scheduled tasks that run with no conversation open.
4. Approval steps, where an agent stops and waits for you.
5. A secrets vault, outside messages and repos.
6. A sandboxed shell and a browser for the agents that code and verify.
7. GitHub access.

Instructions refer to model **levels**; you map them to real models in your engine:

| Level | Agents |
|---|---|
| Strongest | Chief of Staff |
| Strong | Senior Developer, Project Bootstrapper, Ops's weekly audit |
| Strong, different family, with vision | Reviewer (hosted in the EU or US, no data retention) |
| Economy | Junior Developer |
| Small | Ops's routine runs |

## Getting started

jstack is installed like any skill pack: you clone it, you don't fork it. Everything personal lives elsewhere.

1. Clone jstack where your agent engine reads skills, or anywhere it can read:

   ```
   git clone https://github.com/julienpetitcolboc/jstack.git
   ```

2. Tell your engine:

   ```
   Set up jstack from this folder. Stop after each step for my approval:
   1. Check you provide the seven requirements in README.md, and list any that are missing.
   2. Create the six agents in agents/*.md. Propose a model for each level. Give the admin token only to the Project Bootstrapper. Show me each configuration before saving it.
   3. Install the skills in skills/. Show me any external skill's content before installing it.
   Then hand over to Chief of Staff for setup.
   ```

3. Chief of Staff runs `jstack-setup`:
   - it asks five personalization questions, each with a default: language, weekly review time, working hours, default autonomy, quota alerts;
   - it checks what it can and asks you, one step at a time, for the rest (creating a personal token first);
   - it reads your GitHub and proposes up to three places to start.
4. Send your first sentence.

To update: `git pull`. Your settings and habits live in your agents' memory, so an update never touches them. Changing engine? Ask Chief of Staff and Ops to export what they remember.

## Repository layout

```
jstack/
├── agents/              one instruction file per agent
├── routines/            dispatcher, weekly review, nightly maintenance
└── skills/              one SKILL.md folder per skill
```

Where everything else lives:

| What | Where |
|---|---|
| Tickets, claims, progress | GitHub issues, assignees, labels, PRs |
| Project facts (commands, code areas, protected areas, URLs) | Each project's `AGENTS.md` |
| A project's autonomy level | The repo's auto-merge setting |
| Your settings, habits, rejected ideas | Chief of Staff's memory |
| Routine history, quotas, repeated review findings | Ops's memory |
| Metrics | Computed from GitHub when needed |

| Skill | Used by |
|---|---|
| `jstack-core` | everyone |
| `jstack-setup`, `intake`, `spec`, `tickets`, `propose-ideas`, `learn` | Chief of Staff |
| `jstack-audit`, `learn` | Ops |
| `review`, `preview-walkthrough` | Reviewer |
| `acceptance-tests`, `implement` | Senior Developer |
| `implement` | Junior Developer |
| `project-standard`, `team-profile` | Project Bootstrapper |
| `maintenance` | nightly maintenance |

External skills used as they are: `systematic-debugging` from [obra/superpowers](https://github.com/obra/superpowers) (Senior Developer) and `webapp-testing` from [anthropics/skills](https://github.com/anthropics/skills) (Reviewer). Read them before installing and pin their versions.

## Credits

jstack stands on other people's published work:

- [Matt Pocock's skills](https://github.com/mattpocock/skills): grilling before building, specs, vertical slices, TDD, the setup skill.
- [Every's compound engineering](https://github.com/EveryInc/compound-engineering-plugin): plan, work, review, compound; evidence-backed ideation.
- [Superpowers](https://github.com/obra/superpowers) by Jesse Vincent: a fresh agent per task, a reviewer that isn't the builder.
- Lauren Tan and the Grok Bot team: deterministic checks before prose rules, a chief of staff over feature-owning bots, verification artifacts over diffs, the six-seat team structure.
- Steve Yegge: "crons watch, models act".
- Boris Cherny: fix the routine that produces bad PRs, not the PRs.
- Meta's "Agents Rule of Two" for handling untrusted input.

## License

[MIT](LICENSE)
