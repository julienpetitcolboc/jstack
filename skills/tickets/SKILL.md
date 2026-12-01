---
name: tickets
description: Split a spec into small vertical tickets, each verifiable on its own. Used by Chief of Staff right after the spec.
---

# Tickets

## Slicing

- **Vertical**: each ticket goes through every layer it needs (data, API, UI, tests) and delivers visible behaviour.
- **Small**: 400 changed lines at most, excluding tests. When in doubt, cut in two.
- **One code area** where possible, so two Junior Developers don't get in each other's way.
- **The first ticket** is the thinnest end-to-end path: it proves the pieces fit.

## Each ticket (sub-issue of the parent)

```
## Behaviour
What works at the end of the ticket.

## Acceptance criteria
- [ ] Given …, when …, then …   (taken from the spec)

## Done when
One line, checkable without asking anyone: `pnpm test tests/acceptance/42` green, `curl -s localhost:3000/api/x` returns `{"ok":true}`, or a named preview flow recorded. Never "the feature works".

## Area
api | front | workers | …

## Depends on
#12 (or nothing)
```

Labels: `type: …`, `priority: …`, and:

- `status: ready` if nothing blocks it;
- `status: blocked` if it depends on an unmerged ticket;
- `needs: decision` if it waits for a choice from the owner.

## Rules

- A ticket without acceptance criteria doesn't exist: the dispatcher will refuse it.
- A ticket without a done condition doesn't exist either. If the condition is already true at the base commit, the ticket is miswritten: fix it before starting, or it proves nothing.
- The done condition is a predicate, not a time box: "the endpoint returns 200 on the preview for the seeded account", never "spend four hours on it".
- A ticket touching a protected area says so under "Area".
- Team project: only create sub-issues if that's the team's practice. Otherwise, keep the slicing in your memory and pass each slice through a handoff.
