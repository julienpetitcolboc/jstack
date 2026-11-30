---
name: team-profile
description: Read a team project's conventions, read-only, and summarise them for the other agents. Used by the Project Bootstrapper. Never writes to the team's repo.
---

# Team profile

## What you read

- `CONTRIBUTING.md`, `README.md`, `AGENTS.md` if present.
- Issue and PR templates.
- Labels in use and what they mean, any GitHub project board.
- Branch naming and commit style, over the last 30 merged PRs.
- Usual PR size, language of commits and descriptions.
- CI: jobs, commands, required checks.
- Who reviews what (`CODEOWNERS`, review habits).

## What you produce

A short profile, in your memory and in the handoff to whoever works on that repo next:

```
Project Y (team)
- Repo: org/project-y
- Branches: <recorded convention>
- Commits: <recorded style, language>
- PRs: <template, language, usual size>
- Commands: install, lint, test, build
- Code areas: …
- Sensitive areas: …
- Usual reviewers: …
```

Conventions change: refresh the profile from the repo whenever it's older than a few weeks, rather than trusting memory.

## Rules

- Read-only: no commit, no label, no issue, no comment.
- You propose nothing to the team. If a practice looks fragile, note it for the owner only.
- Employer code: only if the employer has allowed it in writing. Otherwise refuse and tell the owner.
