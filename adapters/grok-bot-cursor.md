# Adapter: Grok Bot + Cursor

- **Interface:** a Grok Bot with the `delivery-playbook` skill loaded. One bot can serve several repos; a dedicated bot per big project keeps its context clean.
- **One change:** launch one Cursor cloud agent on the repo with the 3-line prompt from the skill. Its completion wakes the bot once; read its result, do not poll.
- **Several PRs:** create one Cursor Project and send the prompt to its coordinator. The coordinator delegates to cloud agents and messages the bot back with questions and results.
- **GitHub:** the bot files issues through its own GitHub connector, as the owner. Cloud agents use Cursor's GitHub integration, a separate connection that can expire: if a launch fails on access, ask the owner to reconnect it once.
- **pstack on the coding side:** install pstack on the owner's Cursor account (`/add-plugin pstack`); cloud agents load account plugins at start. Turn on Settings → Agents → Sync Skills for Cloud Agents for personal skills. Automations do not load synced skills.
- **Cost:** run `/setup-pstack` in Cursor and pick `small` or `medium`. If a cloud agent ignores that rule, name the model at launch. Avoid frequent routines on the bot; at most an hourly check for ready issues.
- **Review:** Bugbot on the repo; GitHub auto-merge plus required checks for repos in auto mode.
- **Identity:** check the first PR's commits show the owner's noreply address and no trailer.
