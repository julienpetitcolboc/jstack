# Project registry

Read by every agent. Written by the Project Bootstrapper (entries) and Ops (claims, failures, counters, rejected ideas).

## Setup

Kept by Chief of Staff (`jstack-setup` skill).

- [ ] jstack's GitHub access
- [ ] jstack repo (your private copy)
- [ ] jstack GitHub App created, key in the vault
- [ ] Agent container checked
- [ ] Deploy platform up to date, admin protected
- [ ] First project chosen and brought to standard

## Global settings

- Junior Developers in parallel: 2
- State: active   <!-- "paused" stops everything -->
- Model quota thresholds: <short window %> · <weekly %>
- Weekly review: Sunday, 17:00 (audit) and 18:00 (review)
- Nightly maintenance rotation: <project A>, <project B>

---

## <Personal project>

- Mode: personal
- Visibility: public | private, low-stakes
- Level: autopilot | draft
- Repo: <owner>/<project>
- Stack: <e.g. TypeScript, Next.js, PostgreSQL>
- Commands: install `<…>` · lint `<…>` · typecheck `<…>` · test `<…>` · build `<…>`
- Code areas: front (`app/`), api (`server/`), workers (`jobs/`)
- Protected areas: `server/auth/`, `server/payments/`, `migrations/`, `AGENTS.md`, `.github/`
- Deploy platform: <name>
- Preview: <URL per PR>
- Production: <URL>
- Maintenance rotation: flaky tests, dead code, TODOs, dependencies

### Claims in progress
| Ticket | Agent | Since | Attempts |
|---|---|---|---|

### Counters
| Week | PRs merged | Untouched | Reverts | Takeovers | Cost |
|---|---|---|---|---|---|

### Repeated findings
| Finding | Seen | Rule created |
|---|---|---|

### Rejected ideas
| Idea | Date | Reason |
|---|---|---|

---

## <Team project>

- Mode: team
- Repo: <org>/<project>
- Branches: <recorded convention>
- Commits: <style, language>
- PRs: <template, language, usual size>
- Tickets taken: issues assigned to the owner
- Commands: <…>
- Code areas: <…>
- Sensitive areas: <…>
- Usual reviewers: <…>
