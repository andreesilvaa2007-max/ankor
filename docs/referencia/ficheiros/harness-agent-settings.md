# `.harness/agent-settings.json`

> **Estado:** especificação. O exemplo é ilustrativo.

## O que é

Permissões e hooks do agente do `harness task`, gerados em cada tarefa.

## Para que serve

Aplica o menor privilégio ao agente automático e dá-lhe feedback imediato, sem afetar as sessões interativas da pessoa.

## Exemplo

```json
{
  "permissions": {
    "allow": ["Edit", "Bash(harness check:*)", "Bash(./mvnw:*)", "Bash(git commit:*)"],
    "deny": ["Bash(git push:*)", "Bash(curl:*)", "Read(.env)", "Edit(AGENTS.md)", "Edit(.github/**)"]
  },
  "hooks": { "PostToolUse": ["…harness check --fast…"], "Stop": ["…harness check…"] }
}
```

## Quem o edita

- **Depois de gerado:** Ninguém (regenerado em cada tarefa).
- **O agente do `harness task` pode alterá-lo?** Não.

## Notas

O exemplo é ilustrativo; a sintaxe exata segue a documentação de *settings* do agente e é definida no adaptador.

## Ver também

- [ADR-0057](../../explicacao/adr/0057-permissoes-do-agente.md)
- [ADR-0058](../../explicacao/adr/0058-hooks-do-claude-code.md)
- [Visão geral dos ficheiros gerados](../projeto-gerado.md)
