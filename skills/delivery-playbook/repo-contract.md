# Repo contract

What the process needs to know about a repo. The answer to every item should already be in files the repo has. Add something only where a fact is missing, and write it as ordinary project documentation.

## The five facts

| Fact | Where it normally lives | If missing |
|---|---|---|
| **Delivery mode**: `pr`, `draft` or `auto` | A "Merging" or "Delivery" section of `AGENTS.md`; an intro line such as "this project is at the draft level" counts | Treat as `pr` |
| **Deploy method**: what ships `main` and how to see what is live | "Deployment" section of `AGENTS.md`: platform, trigger, production URL, health path | No auto. A PR only |
| **Verify command**: how to prove a change on the real surface | "Commands" section (`check`, `test`, `build`), a smoke workflow, an acceptance folder, a PR preview URL only if `AGENTS.md` documents one | Run the full check commands and a before/after capture; say what is unproven. Do not assume a preview exists |
| **Protected areas**: paths that need the owner's ok | "Protected areas" or "Sensitive areas" section, plus `CODEOWNERS` | `AGENTS.md`, `CODEOWNERS`, `.github/`, CI config, test config, lockfiles, migrations, secrets and env files |
| **Rollback line**: how to undo a bad deploy | "Deployment" section | No auto |

## How the repos you already have map

Nothing here is new. These are the usual homes.

| Need | Existing artifact |
|---|---|
| Commands, structure, conventions | `AGENTS.md` |
| Branches, commits, labels, PR shape | `AGENTS.md` Conventions + `CONTRIBUTING.md` |
| Issue and PR shape | `.github/ISSUE_TEMPLATE/*`, `.github/pull_request_template.md` |
| Ready / blocked / decision signals | Labels `status: ready`, `status: in progress`, `status: blocked`, `needs: decision`; `type:`; `priority:` |
| Done when | A section in the issue template (and in tickets already open); tests follow the repo's own policy |
| Locked tests | `tests/acceptance/<issue>/`, enforced by the existing CI guard |
| Review routing | `CODEOWNERS` |
| Post-deploy proof | an existing smoke workflow; incidents as `incident:` issues |

## The optional block

If `AGENTS.md` has no explicit mode, a PR can add one short section. Neutral wording, no process names:

```markdown
## Delivery

- Merging: pull request, review requested from the owner. Not merged until approved.
- Production: <URL>, deployed from `main` by <platform>. Health: `<path>`.
- Verify a change: `<command>`; after deploy, `<smoke check>`.
- Roll back: <revert the merge commit and redeploy | platform rollback>.
```

For an auto-merge project, replace the first line with: "Merging: squash after required checks pass; protected areas wait for the owner." Do not add this block to a repo that already says the same thing elsewhere. Never write the process, the orchestrator, or the coding agent into it.

## Team repos

The owner does not control them. Do a read-only survey first and conform:

- labels, issue templates, PR template and size habits (look at the last 20 merged PRs),
- branch naming, commit style, review rules, CI names,
- who reviews what (`CODEOWNERS`, recent reviewers),
- whether issues are expected from the owner at all.

Use their conventions, never the owner's personal ones. Mode is `pr`. Do not add files, labels, templates or workflows to a team repo as a side effect.

## Adding the contract to a repo

Only when the owner asks for it, as a normal pull request with an ordinary title such as `docs: document delivery and verification`. Include only the facts that are missing. Never mention how the facts will be used.
