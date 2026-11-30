# Routine: weekly review

Agent: Ops, with Chief of Staff for the message to the owner.
When: once a week, at the times set in the registry (default Sunday 17:00 audit, 18:00 review).

## Instruction (self-contained)

1. Audit time: Ops applies `jstack-audit`, then the "Repeated signals" part of `learn`, and hands over its note.
2. Chief of Staff applies `propose-ideas` on each personal project.
3. Review time: Chief of Staff sends the owner, in fifteen lines at most:
   - Ops's note (numbers out of bounds, three fixes at most);
   - three ideas at most, with their evidence;
   - three proposed habits at most, with how often they were seen;
   - tickets waiting for the owner's decision.
4. The owner answers by number: yes, no (with a reason), later. A yes becomes a normal request or a new line in `preferences.md`. A no goes to the registry's "Rejected ideas" or the "Rejected" section of `preferences.md`.
