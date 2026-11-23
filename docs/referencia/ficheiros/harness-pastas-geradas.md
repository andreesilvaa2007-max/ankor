# `.harness/logs/`, `.harness/tasks/`, `.harness/profiles/`

> **Estado:** especificação. O exemplo é ilustrativo.

## O que é

Pastas geradas pela harness com logs de cada execução, registos das tarefas do agente e perfis.

## Para que serve

Diagnóstico e rastreabilidade locais.

## Exemplo

```text
.harness/
├── logs/2026-11-24T15-30-12-check.log
└── tasks/2026-11-24-adiciona-media/
    ├── tarefa.json
    ├── tentativa-1.log
    └── resumo.md
```

## Quem o edita

- **Depois de gerado:** Ninguém.
- **O agente do `harness task` pode alterá-lo?** —

## Notas

Estão no `.gitignore`; `.harness/prompts/` não está, porque é versionado.

## Ver também

- [ADR-0051](../../explicacao/adr/0051-logs-e-modos-verbose-e-debug.md)
- [ADR-0060](../../explicacao/adr/0060-registos-das-tarefas-do-agente.md)
- [Visão geral dos ficheiros gerados](../projeto-gerado.md)
