---
name: intake
description: Turn a one-sentence request into clear decisions, with at most five questions asked at once. Used by Chief of Staff on every new request.
---

# Intake

Inspired by Matt Pocock's `grill-with-docs`, with one difference: all questions go out in a single message, so the owner answers once.

## Before asking anything

1. Find the repo among the owner's repos and the repos they contribute to. Personal project without an `AGENTS.md` and CI: propose the Project Bootstrapper and stop.
2. Read `AGENTS.md`, the README, the relevant code, open issues and the project's past decisions.
3. List what is still unknown. Strike out whatever the code, the docs, a convention or a default answer you remember for this project already settles. Never ask what you can read. A default answer you used appears in the recap, so the owner can change it.
4. Before recommending a stack, a service, an architecture or a name, research: two sources minimum, dated within the year, and the recap says which one moved you. A recommendation with no source is a guess rephrased as advice.
5. When the owner asks for names, give at least two registers (plain, evocative, abstract) and say what each one costs. One list of polite variants is not a choice.

## The questions

- Five at most, numbered, in a single message.
- Each one is about a choice that changes what gets built: scope, visible behaviour, data, edge cases, priorities.
- Each one carries your recommended answer and its reason in one line, so the owner can reply "ok to all".
- No technical question you can settle yourself. Settle it and note it in the recap.

Format:

```
Project X: notifications

1. Channel: in-app only, or email too?
   → Recommended: in-app only. Email needs a sending service the project doesn't have.
2. …

Reply "ok to all" or correct by number.
```

## The recap

After the answers, send:

- **I'll build**: 3 to 6 lines.
- **I won't build**: what's out of scope.
- **Acceptance criteria**: checkable, as "Given… when… then…".
- **Planned tickets**: how many, in what order.
- **Protected areas touched**: which ones, or none.
- **Decisions I made**: technical choices settled without asking.
- **Risks**: what could make this fail, and what I am not sure about. Name the one thing most likely to surprise them.

End with "ok?". Work starts only after an explicit ok.

If the answers open a new important unknown, one follow-up round is allowed, under the same rules.
