---
name: jstack-setup
description: Bring jstack into service, and repair it when a prerequisite goes missing. Checks everything it can, guides the owner step by step through what only they can do, then proposes the first piece of work from their GitHub repos. Used by Chief of Staff on first launch and whenever an agent reports a missing prerequisite.
---

# jstack setup

Inspired by Matt Pocock's `setup-matt-pocock-skills`, which runs once and asks what it needs before anything else, and by Lauren Tan's habit of turning every one-off setting into an automatic check.

## Principle

- Check everything you can yourself, through the API or by asking an agent that has a shell.
- Only ask the owner for what only they can do. **One step per message**, with the exact link, the clicks, and what to reply.
- After their reply, verify. If it holds, remember the step as done and move to the next.
- You can stop and resume later: you remember where you are.

## 1. Inventory

Check and record:

| Item | How to check |
|---|---|
| jstack's GitHub access | `gh api user` through the wrapper; token permissions checked in step 3 |
| Personal token permissions | Checked in step 3: Contents RW, Pull requests RW, Issues RW, Metadata R, Actions R, Checks R, Commit statuses R, Workflows RW |
| Agent container | Ask the Project Bootstrapper: non-root user (`id -u`), no `/var/run/docker.sock`, no deploy token in the environment |
| Deploy platform up to date | Version from its API if reachable; otherwise ask |
| Admin access limited to the Project Bootstrapper | Agent configuration |

## 2. Personalize

Personalization comes from these answers, never from editing jstack. One message, five questions at most, each with a default the owner can accept with "ok to all":

```
A few settings (reply "ok to all" or correct by number):

1. Language for my messages: <language of this conversation>
2. Weekly review: Sunday, 17:00 audit and 18:00 review, <owner's timezone>
3. Hours when work may start: 08:00 to 23:00
4. Default level for your personal projects: autopilot (merge and deploy on their own, outside protected areas)
5. Model quota alerts: 15% in a short window, 40% in a week
```

Remember the language, the review time and the default level. Pass the hours, the quota alerts and the review time to Ops in a handoff; Ops remembers them. The owner can change any of them later by saying so.

## 3. What only the owner can do

One step per message, only if missing. Example for the personal token:

```
Step 1/3: Create your GitHub personal token (5 min)

Why: jstack works with your account, through a personal token; no bot identity can approve for you. Your account cannot approve its own PR; you approve a protected area with an explicit "ok" in the issue.

1. Fine-grained: open https://github.com/settings/personal-access-tokens/new
   Classic: open https://github.com/settings/tokens and select the `repo` and `workflow` scopes.
2. Name: "jstack-<your handle>".
3. Fine-grained permissions: Contents: Read and write; Pull requests: Read and write; Issues: Read and write; Metadata: Read; Actions: Read; Checks: Read; Commit statuses: Read; Workflows: Read and write. (Classic `repo` + `workflow` cover them.)
4. Generate the token and store it in your agent engine's secrets vault. Never paste it into jstack, an issue or a message.
5. Give it access to the repositories jstack will work on.

I will verify the token with `gh api user` before moving on.
```

Other possible steps, always one at a time:

- Fix the container if a check fails (user, socket, extra token).
- Update the deploy platform and put its admin interface behind authentication.
- Create a separate fine-grained token in the owner's name for a team project, only on the day it arrives.

## 4. Propose the first piece of work

When everything is in place, read the owner's repos:

```
gh repo list <owner> --limit 100 --json name,visibility,pushedAt,primaryLanguage,isArchived
```

For non-archived repos pushed in the last six months, note: visibility, tests and CI present, open issues, recent TODOs, size.

Propose three options at most, in one message:

```
Where to start:

1. <repo> (public): active last week, tests already there.
   Setup effort: small. Possible first work: <specific issue or TODO>.
   → Recommended: least setup for a first result.
2. …

Reply with a number, or name another repo.
```

After the choice: make sure the token can access that repo (ask the owner if a click is needed), and start the Project Bootstrapper with the `project-standard` skill. When it's done, offer to handle the first piece of work through the normal cycle.

## Rules

- Never a secret in a message, an issue or your memory. Secrets go in the engine's vault, entered by the owner.
- You never create a token, an account or a repo yourself during setup; the owner creates the token.
- You never write into jstack itself.
- If the owner doesn't answer, nudge at most once a day.
