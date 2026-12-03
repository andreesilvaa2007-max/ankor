# Tutorial: your first project with Ankor

In this tutorial you create a Java project, check it, break it on purpose to see what Ankor reports, run the program and, optionally, hand a small task to an agent. It takes about fifteen minutes, most of it the first image build and the first Maven downloads.

You need Git, Docker with the Compose plugin (on Ubuntu, `sudo apt install docker.io docker-compose-v2`) and [uv](https://docs.astral.sh/uv/), and Ankor installed (see [Install](https://github.com/andreesilvaa2007-max/ankor/blob/main/README.md#install)). Git must know your name and email (`git config --global user.name` and `user.email`).

## 1. Check your computer

```sh
ankor doctor
```

Every line under `system:` should start with ✓. A ✗ comes with the command that fixes it, for example starting Docker.

## 2. Create a project

```sh
ankor new notas --lang java
```

Ankor asks for the package, the licence, the analysis profile and the coverage thresholds; press Enter to accept each default. It then writes the files, makes the first commit, installs the Git hooks, builds the project's image and runs a first check:

```text
✓ files  30 files from the java pack
✓ user ids  .env: the container runs with your user id
✓ git  repository on main, first commit 73ee0c2
✓ hooks  pre-commit, commit-msg and pre-push
✓ image 5.5s
First ankor check:
✓ format 22.3s
✓ checkstyle 19.8s
✓ compile 22.3s
✓ tests 35.6s
✓ coverage 1.2s
✓ spotbugs 26.7s
Created notas
```

The project starts with one class named after it, `Notas.java`, and its test. They only exist so the project builds and passes its checks from the start; you replace them with your program.

## 3. Check the project

```sh
cd notas
ankor check
```

Each step runs inside the project's container: formatting (Spotless), conventions (Checkstyle), compilation with NullAway, tests, coverage (at least 80% of lines and 70% of branches by default) and SpotBugs. The first run downloads dependencies; later runs take seconds.

## 4. Break something on purpose

Add a method that returns `null` where a value is expected, to `src/main/java/.../Notas.java`:

```java
  static String nothing() {
    return null;
  }
```

Run `ankor check` again:

```text
✓ format 1.7s
✓ checkstyle 2.9s
✗ compile 4.0s
    src/main/java/.../Notas.java:30  [NullAway] returning @Nullable expression from method with @NonNull return type
- tests  needs compile
- coverage  needs tests
- spotbugs  needs compile
```

NullAway found the problem with its file and line, and the steps that need a compiled project were skipped. Mark the method `@Nullable` (from `org.jspecify.annotations`), or remove it, and the check passes again. The whole output of every step is in `.ankor/logs/`.

## 5. Run the program

```sh
ankor run
```

Ankor builds the jar inside the container and runs it. Arguments after `--` go to the program: `ankor run -- 12 15 18`.

## 6. Commit with the hooks

```sh
git add -A
git commit -m "changed things"
```

The commit is refused, because the message does not follow Conventional Commits. `git commit -m "feat: add the first feature"` is accepted, after the hooks check whitespace, secrets and, when Java files changed, `ankor check --fast`. Before each `git push`, the hooks run the whole `ankor check`.

## 7. Optional: hand a task to an agent

This step uses Claude Code, and therefore your Claude subscription or API credits.

```sh
ankor agent login
ankor task "Add a method that returns the average of a list of numbers, with tests"
```

Ankor creates a branch `agent/<id>`, lets the agent work inside the container, restores any file the agent may not change, commits the result and runs `ankor check`. If the check fails, the agent gets the errors and tries again, up to three times. At the end Ankor shows what changed and asks whether to keep the branch, discard it or open a pull request.

## Next steps

- [How-to guides](../how-to/README.md) for specific tasks.
- [Commands](../reference/commands.md) and [`.ankor.yaml`](../reference/ankor-yaml.md) for every option.
- [Architecture](../explanation/architecture.md) and the [decisions](../explanation/adr/README.md) behind Ankor.
