# `.harness/prompts/task.md.j2`

> **Estado:** especificação. O exemplo é ilustrativo.

## O que é

Template Jinja2 do pedido que o `harness task` envia ao agente.

## Para que serve

Permite a cada equipa ajustar as instruções dadas ao agente em modo automático.

## Exemplo

```jinja
Tarefa: {{ pedido }}

Antes de começar, lê o AGENTS.md.
Quando terminares, corre `harness check --json` e corrige os erros.
Não alteres ficheiros fora do projeto. Usa Conventional Commits.
```

## Quem o edita

- **Depois de gerado:** Equipa.
- **O agente do `harness task` pode alterá-lo?** Não.

## Ver também

- [ADR-0054](../../explicacao/adr/0054-modo-headless-e-como-se-passa-a-tarefa.md)
- [Jinja2](https://jinja.palletsprojects.com/) (documentação oficial)
- [Visão geral dos ficheiros gerados](../projeto-gerado.md)
