# Run an agent task and review the result

Before you start, commit or stash your changes: the agent's work must stay separate from yours. The agent must be logged in ([Log the agent in](log-the-agent-in.md)).

1. Describe the task:

   ```sh
   ankor task "Add a command that prints the average of the numbers given, with tests"
   ```

   Longer tasks can come from a file (`--file task.md`) or a GitHub issue (`--issue 12`; the pull request then closes it).

2. Follow the attempts. Each attempt ends with `ankor check`:

   ```text
   ✗ attempt 1 95.2s  agent: completed, 18 turns
   ✓ attempt 2 41.7s  agent: completed, 6 turns
   ```

   If an attempt changed a file the agent may not touch (for example `Dockerfile` or a new `compose.override.yaml`), Ankor restores it, says so in the attempt's line and tells the agent.

3. Choose what to do with the result. With you at the terminal, Ankor shows the changed files and asks:

   - `keep`: the work stays on the branch `agent/<id>`; review it with `git log main..agent/<id>` and `git diff main...agent/<id>`, then merge it as you would any branch;
   - `discard`: the branch is deleted;
   - `pr` (projects created with `--github`): the branch is pushed and a pull request opened, as a draft if the check failed.

   When Ankor runs without a terminal (in a script), it opens the pull request if the project has GitHub, or keeps the branch.

Each task is recorded in `.ankor/tasks/<id>/`: `task.json` (attempts, duration, cost, why it stopped), `attempt-N.log` (the agent's output) and `summary.md`, which is also the pull request's description.

## Limits

The defaults are in `.ankor.yaml` under `agent`: 3 attempts, 10 minutes and 30 turns per attempt, 30 minutes per task, and an optional cost budget (`max_cost_usd`). `--max-attempts N` overrides the attempts for one task. A task also stops when two attempts in a row end with the same errors.
