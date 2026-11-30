---
name: team-profile
description: Record a team project's conventions, read-only, into the jstack registry. Used by the Project Bootstrapper. Never writes to the team's repo.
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

## What you write

The project's entry in `projects.md`, mode `team`:

```
## Project Y
- Mode: team
- Repo: org/project-y
- Branches: <recorded convention>
- Commits: <recorded style, language>
- PRs: <template, language, usual size>
- "Ready" label: none, we take issues assigned to the owner
- Commands: install, lint, test, build
- Code areas: …
- Sensitive areas: …
- Usual reviewers: …
```

## Rules

- Read-only: no commit, no label, no issue, no comment.
- You propose nothing to the team. If a practice looks fragile, note it for the owner only.
- Employer code: only if the employer has allowed it in writing. Otherwise refuse and tell the owner.
