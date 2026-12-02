# Adapter: patrol (GitHub triggers)

`bin/jstack-patrol` tells the chief of staff when GitHub has something new for you. It uses no model and no tokens. Copy it to `~/.local/bin/jstack-patrol` on the coding machine and run it on a timer. It adds nothing to your repos and uses no GitHub Actions.

## What it watches

All repos your GitHub login can reach, personal and organisations:

- `GET /notifications`, conditional (`If-Modified-Since`; a 304 means nothing and costs no rate limit). Reasons kept: `assign`, `review_requested`, `mention`, `team_mention`.
- Search: open issues assigned to you, open PRs that ask for your review. GitHub never notifies you of your own actions, so a self-assigned issue shows up only here.

It skips bot authors (Dependabot and the like) and anything it has already reported. Notifications are never marked as read. The first real run records what exists as seen and sends nothing.

## What it sends

One POST per run, only when something is new:

```json
{"kind":"github","items":[{"reason":"assign","repo":"owner/name","type":"Issue","title":"...","url":"https://github.com/owner/name/issues/1"}]}
```

At most 20 items per run; only the items sent are marked as seen, the rest follow on the next runs. If the POST fails, nothing is marked as seen and the next run tries again.

## Config (on the coding machine, never in a repo)

In `~/.config/jstack/` (mode 600), a webhook-triggered routine on the chief of staff's platform:

| Files | Use |
|---|---|
| `github-url`, `github-secret` | the webhook for GitHub events (preferred) |
| `wake-url`, `wake-secret` | the thread-finished webhook, used when the github pair is absent; the routine must then tell `kind: github` from `{threadId, role, status}` |

The secret is sent as `Authorization: Bearer`. State lives in `~/.jstack/patrol-state.json`.

## Install

Needs `bash`, `curl`, `jq`, `flock` and a logged-in `gh` (or `GH_TOKEN`). The `repo` scope covers notifications.

```
install -m 755 bin/jstack-patrol ~/.local/bin/jstack-patrol
jstack-patrol --check        # login, scopes, tools, which webhook
jstack-patrol --dry-run --ignore-seen   # what a run would send, nothing sent
jstack-patrol --baseline     # mark what exists as seen
```

`~/.config/systemd/user/jstack-patrol.service`:

```
[Unit]
Description=jstack patrol

[Service]
Type=oneshot
ExecStart=%h/.local/bin/jstack-patrol
```

`~/.config/systemd/user/jstack-patrol.timer`:

```
[Unit]
Description=jstack patrol every 5 minutes

[Timer]
OnBootSec=2min
OnUnitActiveSec=5min

[Install]
WantedBy=timers.target
```

```
systemctl --user daemon-reload && systemctl --user enable --now jstack-patrol.timer
loginctl enable-linger "$USER"   # keeps the timer running without a session
```

Cron works as well: `*/5 * * * * $HOME/.local/bin/jstack-patrol`.

## Options

`--dry-run`, `--ignore-seen`, `--baseline`, `--check`. Environment: `JSTACK_CONFIG_DIR`, `JSTACK_PATROL_STATE`, `JSTACK_PATROL_REASONS`, `JSTACK_PATROL_MAX_ITEMS`, `JSTACK_GITHUB_API`, `GH_TOKEN`.
