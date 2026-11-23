# `.claude/`

> **Estado:** especificação. O exemplo é ilustrativo.

## O que é

Pasta de configuração do Claude Code no projeto: comandos personalizados (`/check`, `/task`) e skills.

## Para que serve

Dá atalhos a quem usa o Claude Code e instruções detalhadas que só entram no contexto quando são relevantes.

## Exemplo

```text
.claude/
├── commands/
│   ├── check.md      # /check → corre harness check --json e resume os erros
│   └── task.md       # /task <descrição> → harness task
└── skills/
    └── harness/      # como usar a harness neste projeto
```

## Quem o edita

- **Depois de gerado:** Equipa.
- **O agente do `harness task` pode alterá-lo?** Não.

## Notas

Ver a documentação oficial do Claude Code (comandos personalizados e skills).

## Ver também

- [ADR-0023](../../explicacao/adr/0023-como-o-agente-conhece-e-usa-a-harness.md)
- [Visão geral dos ficheiros gerados](../projeto-gerado.md)
