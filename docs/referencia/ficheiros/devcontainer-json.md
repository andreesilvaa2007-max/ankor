# `.devcontainer/devcontainer.json`

> **Estado:** especificação. O exemplo é ilustrativo.

## O que é

Configuração do devcontainer: diz ao editor para trabalhar dentro do contentor.

## Para que serve

O editor (autocompletar, erros, debugger) usa o mesmo ambiente que a CI e o agente.

## Exemplo

```jsonc
// Gerado pela harness v0.3.0 — editor dentro do contentor. Documentação: docs/…/devcontainer-json.md
{
  "name": "notas",
  "dockerComposeFile": "../compose.yaml",
  "service": "app",
  "workspaceFolder": "/workspace",
  "customizations": { "vscode": { "extensions": ["vscjava.vscode-java-pack"] } }
}
```

## Quem o edita

- **Depois de gerado:** Equipa.
- **O agente do `harness task` pode alterá-lo?** Sim.

## Ver também

- [ADR-0017](../../explicacao/adr/0017-ambiente-isolado.md)
- [Dev Container metadata reference](https://containers.dev/implementors/json_reference/) (documentação oficial)
- [Visão geral dos ficheiros gerados](../projeto-gerado.md)
