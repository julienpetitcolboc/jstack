# Routine: nightly maintenance

Agent: started by Ops, work done by the Junior Developer.
When: every night at 02:00, as a scheduled task of the engine.

## Instruction (self-contained)

1. Read `projects.md`. Take the next personal project in the rotation, and the next task in its own rotation.
2. If the registry says "paused", or that task is paused, stop.
3. Apply the `maintenance` skill.
4. Record the result in the registry: PR opened, or nothing.

If the engine runs scheduled tasks under the owner's identity, give them GitHub access only, and check that the protection on `main` includes administrators.
