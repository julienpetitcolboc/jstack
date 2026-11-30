# Project registry

<!-- Template. jstack-setup copies it into the owner's private state repo; never edit the copy in jstack itself. -->

Read by every agent. Written by the Project Bootstrapper (entries) and Ops (claims, failures, counters, rejected ideas).

## Setup

Kept by Chief of Staff (`jstack-setup` skill).

- [ ] jstack's GitHub access
- [ ] State repo created from these templates
- [ ] jstack GitHub App created, key in the vault
- [ ] Agent container checked
- [ ] Deploy platform up to date, admin protected
- [ ] First project chosen and brought to standard

## Global settings

- Owner: <GitHub handle>
- Timezone: <timezone>
- Hours when work may start: 08:00–23:00
- Default level for personal projects: autopilot
- Junior Developers in parallel: 2
- State: active   <!-- "paused" stops everything -->
- Model quota thresholds: 15% short window · 40% weekly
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
