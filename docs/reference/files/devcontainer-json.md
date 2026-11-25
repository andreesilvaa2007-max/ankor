# `.devcontainer/devcontainer.json`

> **Status:** implemented. The example is shortened; the template in `src/ankor/packs/java/template/` is the full version.

## What it is

Devcontainer configuration: tells the editor to work inside the container.

## Purpose

The editor (completion, diagnostics, debugger) uses the same environment as CI and the agent.

## Example

```jsonc
{
  "name": "notas",
  "dockerComposeFile": "../compose.yaml",
  "service": "app",
  "workspaceFolder": "/workspace",
  "remoteUser": "dev",
  "updateRemoteUserUID": true,
  "overrideCommand": true,
  "customizations": { "vscode": { "extensions": ["vscjava.vscode-java-pack"] } }
}
```

## Ownership

- **Edited after generation by:** The team.
- **May the `ankor task` agent change it?** No; required changes are described in the pull request.

## See also

- [ADR-0017](../../explanation/adr/0017-isolated-environment.md)
- [ADR-0065](../../explanation/adr/0065-agent-access-to-environment-configuration.md)
- [Dev Container metadata reference](https://containers.dev/implementors/json_reference/) (official documentation)
- [Overview of generated files](../generated-project.md)
