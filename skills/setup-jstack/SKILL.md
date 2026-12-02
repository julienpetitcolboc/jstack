---
name: setup-jstack
description: Use when Julien wants to see or change which models jstack uses for the plan, code and review roles, or how many code threads may run in parallel (max_parallel), or when a launch fails because a configured model is gone. Shows the current roles, lists the models the T3 server offers, and writes ~/.jstack/models.conf (roles and max_parallel).
---

# Setup jstack

Write `~/.jstack/models.conf`, the file the chief-of-staff skill reads to pick the model of each role and how many code threads may run at once. Same idea as pstack's `/setup-pstack`: detect what is available, show the current choices, confirm, validate, overwrite the whole file so re-runs stay idempotent.

If you talk to Julien from a phone or by voice: one short question at a time, no lists read aloud, say the roles in one sentence.

## The roles

| Role | Job | Default |
|---|---|---|
| `plan` | reads the repo, writes the implementation plan | `claudeAgent claude-opus-5-5` |
| `code` | implements the plan, runs tests, opens the PR | `opencode opencode-go/deepseek-v4.1-flash` |
| `review` | separate read-only review of the PR | `claudeAgent claude-sonnet-5-5` |

One more setting, not a role:

| Setting | Job | Default |
|---|---|---|
| `max_parallel` | maximum number of code threads running at the same time, in total | `2` |

## Steps

### 1. Detect available models

Call `orchestrator_capabilities` on the T3 server (MCP namespace `user-t3code`). The result is the dependable source. For each provider, keep `providerInstanceId` as the provider and each model `id` as the model. Skip providers whose `constraints` say "Provider instance is disabled" or that list no models. A model list can be partial (`omittedModels`): call again with `search` to find a specific one. Options per model (for example `effort`, `variant`) are in `options` with their `values` and `default`.

If the call fails or returns nothing, ask Julien to paste the provider and model he wants. Never write a provider or model you have not confirmed is offered. If you cannot reach T3 at all, say so and stop.

### 2. Load current state

If `~/.jstack/models.conf` exists, read it and treat its lines as the current choices. A role with no line takes the default in the table. A line for a role that is not `plan`, `code` or `review` is dropped. A `max_parallel: <n>` line is kept and read as the setting. Without one, it is 2. If the file does not exist, start from the defaults. If your platform has no writable home, keep the same text in the bot's memory under the name `jstack-models`.

### 3. Show and confirm

Show each role with its provider and model, and mark any choice that is not in the detected set as needing a new pick. Ask whether to accept as-is or change a role. Offer the detected models as options (a few, not the whole catalog), prefer a choice widget over free text when one exists. One role at a time. Then `max_parallel`: say the current value in one sentence and ask whether to keep it. Accept a whole number from 1 to 5. If a model has options, offer the default, and ask about options only if Julien brings them up.

Warnings, say each one once and let Julien decide:

- **Non-Claude `review`.** Plan mode is only truly enforced by Claude. On other providers (checked with DeepSeek on OpenCode), a plan-mode thread can still write files through bash, so the review could change the PR. Recommend a Claude model. If Julien insists, keep his choice. The chief of staff will then check the PR head and the worktree after every review.
- **Non-Claude `plan`.** Same reason, the plan thread must not change anything. Same handling.
- **Same model for `code` and `review`.** A model that reviews its own work tends to agree with itself. Recommend a different one.
- **High `max_parallel`.** Above 3, the limit is usually Julien's own review capacity and the machine, not the factory. Recommend 2 or 3, and let him decide.
- **Expensive `code` model.** The code role does the most tokens. If Julien picks an Opus-class model for it, mention the cost once.

### 4. Validate

Every provider and model written must be in the detected set (or confirmed by Julien after step 1 failed). Option values must be among the listed `values`. `max_parallel` must be a whole number from 1 to 5. If not, stop and ask again.

### 5. Write the file

Write `~/.jstack/models.conf`, creating `~/.jstack` if needed. Overwrite the whole file. Format: one line per role, `<role>: <provider> <model> [key=value ...]`, then one line `max_parallel: <n>`. Provider and model are separated by one space. Model ids may contain `/`. Shape:

```
# jstack model configuration. One line per role. Delete a line to fall back to the default.
# role: provider model [option=value ...]
# defaults: 1
plan: claudeAgent claude-opus-5-5
code: opencode opencode-go/deepseek-v4.1-flash
review: claudeAgent claude-sonnet-5-5
max_parallel: 2
```

### 6. Keep project defaults in line (optional)

The `code` role is also the safety-net default model of each T3 project the factory knows. Offer once to apply it: for each project from `t3_project_list` that Julien names (never all of them without asking), `t3_project_update` with `defaultModelSelection` set to the `code` role. Projects he did not name keep their setting.

### 7. Confirm

Say in one sentence that the file is written and applies from the next request. Re-running this skill updates it.


The wake notifier (`~/.local/bin/jstack-notify`, plus `~/.config/jstack/wake-url` and `wake-secret`) and the GitHub patrol (`~/.local/bin/jstack-patrol` with its timer, and optionally `github-url` and `github-secret` in the same folder) are one-time installs on the coding machine. This skill does not set them up. The work queue (`~/.jstack/queue.json`) is written by the chief of staff, not by this skill. Never write a webhook URL or a secret into `models.conf`, `queue.json` or any repo.
