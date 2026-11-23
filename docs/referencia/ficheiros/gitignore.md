# `.gitignore`

> **Estado:** especificação. O exemplo é ilustrativo.

## O que é

Lista de ficheiros e pastas que o Git ignora.

## Para que serve

Impede que artefactos de build, logs e segredos entrem no repositório.

## Exemplo

```gitignore
target/
.env
.harness/logs/
.harness/tasks/
.harness/profiles/
```

## Quem o edita

- **Depois de gerado:** Equipa.
- **O agente do `harness task` pode alterá-lo?** Sim.

## Ver também

- [ADR-0051](../../explicacao/adr/0051-logs-e-modos-verbose-e-debug.md)
- [ADR-0056](../../explicacao/adr/0056-credenciais-do-agente-no-contentor.md)
- [gitignore](https://git-scm.com/docs/gitignore) (documentação oficial)
- [Visão geral dos ficheiros gerados](../projeto-gerado.md)
