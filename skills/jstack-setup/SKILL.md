---
name: jstack-setup
description: Bring jstack into service, and repair it when a prerequisite goes missing. Checks everything it can, guides the owner step by step through what only they can do, then proposes the first piece of work from their GitHub repos. Used by Chief of Staff on first launch and whenever an agent reports a missing prerequisite.
---

# jstack setup

Inspired by Matt Pocock's `setup-matt-pocock-skills`, which runs once and asks what it needs before anything else, and by Lauren Tan's habit of turning every one-off setting into an automatic check.

## Principle

- Check everything you can yourself, through the API or by asking an agent that has a shell.
- Only ask the owner for what only they can do. **One step per message**, with the exact link, the clicks, and what to reply.
- After their reply, verify. If it holds, tick the step in the "Setup" section of `projects.md` and move to the next.
- You can stop and resume later: the "Setup" section says where you are.

## 1. Inventory

Check and record:

| Item | How to check |
|---|---|
| jstack's GitHub access | `gh auth status` |
| jstack repo present | `gh repo view <owner>/jstack` (or the name in the registry) |
| jstack GitHub App | `gh api /user/installations` |
| Agent container | Ask the Project Bootstrapper: non-root user (`id -u`), no `/var/run/docker.sock`, no deploy token in the environment |
| Deploy platform up to date | Version from its API if reachable; otherwise ask |
| Admin access limited to the Project Bootstrapper | Agent configuration |

## 2. What only the owner can do

One step per message, only if missing. Example for the App:

```
Step 1/3: Create the jstack GitHub App (5 min)

Why: in your projects, PRs will come from this App, and you'll be able to approve them.

1. Open https://github.com/settings/apps/new
2. Name: "jstack-<your handle>". Untick "Webhook active".
3. Repository permissions: Contents, Pull requests, Issues, Checks: read and write. Nothing else.
4. Create the App, generate a private key and store it in your agent engine's secrets vault as JSTACK_APP_KEY.
5. Install the App on "Only select repositories". We'll pick the repos next.

Reply "done" when it's done.
```

Other possible steps, always one at a time:

- Fix the container if a check fails (user, socket, extra token).
- Update the deploy platform and put its admin interface behind authentication.
- Create a fine-grained token in the owner's name, only on the day a first team project arrives.

## 3. Propose the first piece of work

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

After the choice: install the App on that repo (ask the owner if a click is needed), add the repo to the registry and start the Project Bootstrapper with the `project-standard` skill. When it's done, offer to handle the first piece of work through the normal cycle.

## Rules

- Never a secret in a message, an issue or the registry. Secrets go in the engine's vault, entered by the owner.
- You never create an App, a token or an account yourself.
- If the owner doesn't answer, nudge at most once a day.
