---
description: Hand a task to an agent that works on a separate branch and verifies its result
argument-hint: <what should be done>
---

Run `ankor task "$ARGUMENTS"` in this project and wait for it to finish. Ankor creates a branch, runs an agent in the project's container, checks the result with `ankor check` and keeps or proposes the change. Then report what Ankor printed: the branch, whether `ankor check` passed, and what is left to do.
