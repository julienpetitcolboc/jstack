# Queue format (`~/.jstack/queue.json`)

The chief of staff keeps this file on the coding machine. It is the work queue: what is running, what is waiting, and what was set aside for the owner. It is not a git repo and must never be committed. The chief of staff reads and writes it through a short thread on the `code` model (`cat` or `jq`), not by guessing. Any key not listed here is ignored.

Create the file with empty lists if it is missing:

```json
{"running":[],"queued":[],"needs_julien":[]}
```

## Limits

- `max_parallel` comes from `~/.jstack/models.conf` (default 2). It is the maximum number of code threads running at once, in total.
- At most one code thread per repository. No exception for disjoint paths.
- Review threads are read-only and short: at most 2 at a time, not counted in `max_parallel`.

## Shape

```json
{
  "running": [
    {
      "id": "assign:owner/name#12",
      "threadId": "mcp:…",
      "repo": "owner/name",
      "title": "Add greet",
      "reason": "assign",
      "type": "Issue",
      "number": 12,
      "url": "https://github.com/owner/name/issues/12",
      "branch": "add-greet",
      "pr": 34,
      "startedAt": "2026-12-02T22:00:00Z"
    }
  ],
  "queued": [
    {
      "id": "review_requested:owner/name#8",
      "repo": "owner/name",
      "title": "Review the greet change",
      "brief": "…",
      "reason": "review_requested",
      "type": "PullRequest",
      "number": 8,
      "url": "https://github.com/owner/name/pull/8",
      "owns": ["src/api/"],
      "queuedAt": "2026-12-02T21:00:00Z",
      "snapshot": {
        "updatedAt": "2026-12-02T20:50:00Z",
        "commentsCount": 3,
        "state": "open",
        "assignees": ["julienpetitcolboc"],
        "linkedPrs": [],
        "linkedBranches": []
      }
    }
  ],
  "needs_julien": [
    {
      "id": "assign:owner/name#12",
      "repo": "owner/name",
      "title": "Add greet",
      "reason": "assign",
      "type": "Issue",
      "number": 12,
      "url": "https://github.com/owner/name/issues/12",
      "queuedAt": "2026-12-02T21:00:00Z",
      "heldAt": "2026-12-02T22:10:00Z",
      "holdReason": "new comment since it was queued",
      "snapshot": {
        "updatedAt": "2026-12-02T20:50:00Z",
        "commentsCount": 3,
        "state": "open",
        "assignees": ["julienpetitcolboc"],
        "linkedPrs": [],
        "linkedBranches": []
      }
    }
  ]
}
```

`id` is stable: `<reason>:<repo>#<number>` for a GitHub item, or a unique slug for a request the owner typed in the chat. `reason` is `review_requested`, `assign`, `mention`, `team_mention`, or `request` (a message from the owner). `owns` is optional. `brief` is optional until the item is framed. `pr` and `branch` appear on `running` once they exist. Timestamps are UTC ISO-8601.

`snapshot` is taken when the item is queued, and is the baseline for the freshness check.

## Priority

When a slot frees, pick the first item in `queued` that:

1. has `reason` `review_requested`, then `assign`, then anything else;
2. at equal reason, has the oldest `queuedAt`;
3. is for a repository that has no item in `running`.

A review-only item (`review_requested`) counts toward the 2 review threads, not toward `max_parallel`. It still waits if that repo already has a code thread, or if 2 review threads are already running.

## Taking an item off the queue

Do this every time, including when the owner's message is the source, just before launch:

1. Read the issue or pull request as it is now (comments, state, assignees, linked pull requests and branches).
2. Compare it to `snapshot` and to `queuedAt`.
3. Set the item aside if any of these is true:
   - a new comment arrived after it was queued;
   - the issue or pull request was closed;
   - the issue was reassigned (the owner is no longer an assignee, or the assignee list changed);
   - a pull request or branch from a colleague (anyone but the owner) is now linked to the issue.
4. If it is set aside: move it from `queued` to `needs_julien`, set `heldAt` and a one-line `holdReason`, and tell the owner. Do not start a thread.
5. Do not set it aside for a draft pull request this factory already opened on the same item.
6. If nothing changed: move it to `running`, launch the thread, store `threadId`, then `branch` and `pr` once they exist.

## When a slot frees

The wake of a finishing thread starts the next item. A slot frees on `merged`, on `closed`, on an escalation that ends the run, or on `failed` when the run will not be retried. `needs-you` does not free the slot: that thread is still occupying it. `completed` on a code thread does not free the slot either, until the pull request is merged or closed or the run is ended.

After freeing the slot, remove the item from `running`, pick the next item as above, run the freshness check, and launch if a slot is free. Tell the owner once in the form "3 en attente, 2 en cours", not for every enqueue.

A GitHub backlog (items already present when the patrol was first installed) is not written into this file until the owner has validated the triage.
