---
name: project-standard
description: Bring one of the owner's personal projects up to standard (CI, protection, templates, AGENTS.md, deployment), or create a new project that starts at standard. Used by the Project Bootstrapper.
---

# Project standard

The result must look like a well-kept repo, with no trace of jstack.

## 1. Survey what exists

Stack, package manager, test, lint and build commands, current deployment, folders. Note what's missing compared to the list below.

## 2. One "chore: project setup" PR with what's missing

| File | Content |
|---|---|
| `.github/workflows/ci.yml` | On every PR: install, lint, typecheck, tests, build. Minimal permissions (`contents: read`). Actions pinned by SHA. |
| `.github/workflows/guards.yml` | Size: fails above 400 changed lines excluding tests. Locked tests: fails if an existing test, or an already committed file in `tests/acceptance/<issue>/`, changes. Fails on conflict markers. |
| `.github/workflows/review.yml` | Runs the review on every ready PR. Required check. |
| `.github/workflows/smoke.yml` | After deployment: smoke test; on failure, opens a revert PR. |
| `.github/workflows/incident.yml` | Receives `repository_dispatch` (monitoring, deploy platform) and opens an issue, deduplicated by a key in the title. |
| `.github/pull_request_template.md` | Why, What changes, How to verify, Watch out for. |
| `.github/ISSUE_TEMPLATE/` | Feature, bug. |
| `CODEOWNERS` | The owner for protected areas, `AGENTS.md`, `.github/`, the test config. |
| `AGENTS.md` | Under 100 lines: commands, structure, conventions, code areas, protected areas. The owner reviews it. |
| `CONTRIBUTING.md` | Branches, commits, labels, how a PR goes. |
| `renovate.json` | Auto-merge minor updates after 14 days and green CI. |
| `tests/acceptance/` | Empty folder with a one-line README. |

Plus the standard labels, created through the API.

## 3. Settings (after the PR is merged)

Check the repo's visibility first.

Prepare the exact list of `gh api` calls and present it at the approval step.

**Public repo:**

- protection rule on `main`: PR required, one approval, code owner review, required checks (`ci`, `guards`, `review`), no force push, administrators included;
- auto-merge enabled on the repo.

**Private, low-stakes repo** (GitHub Free doesn't enforce protection there):

- `.github/workflows/merge-gate.yml`: the only workflow that merges. It requires `ci`, `guards`, `review` and `proof` to be green, plus the owner's approval if a `CODEOWNERS` path is touched.
- `.github/workflows/audit-main.yml`: on every push to `main`, checks that the commit came from a PR merged by the gate. Otherwise, opens a revert PR and an alert issue.
- Both files are added in the step 2 PR.

**In both cases:**

- the jstack GitHub App installed, with no bypass rights;
- automatic deployment of `main` and a preview per PR on the project's deploy platform, recorded in the registry.

Apply nothing before the owner's explicit approval. Then verify: a direct push to `main` must be refused.

## 4. The registry

Add or update the project's entry in `projects.md`: mode `personal`, visibility, level, commands, code areas, protected areas, preview and production URLs.

## New project

Same steps, starting from an empty repo created with `gh repo create --private`, with a first skeleton that builds and one passing test.
