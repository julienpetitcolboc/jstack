---
name: acceptance-tests
description: Write a ticket's acceptance tests before any code, from its criteria. Used by the Senior Developer.
---

# Acceptance tests

Tests written by the agent that writes the code often lock in its own bugs. Here, a strong model writes the tests first, and nobody touches them afterwards.

## Steps

1. Read the ticket, the parent spec and `AGENTS.md`.
2. Create the branch following the project's conventions.
3. For each acceptance criterion, write at least one test:
   - at the behaviour level, through the public interface (API, page, command), not internal details;
   - covering the nominal case and the edge cases named in the spec;
   - readable: the test name restates the criterion.
4. Put them in `tests/acceptance/<issue>/` (personal project) or wherever the team keeps its tests (team project).
5. Run them on the current code. They must fail, and for the right reason: the feature is missing, not a syntax or import error.
6. One commit: `test(<area>): acceptance tests for #<issue>`.
7. List the test files in the issue. From now on they are locked.

## Never

- Write production code.
- Keep a test that already passes: it proves nothing. Rewrite it.
- Write a test that depends on the network, the clock or execution order.
