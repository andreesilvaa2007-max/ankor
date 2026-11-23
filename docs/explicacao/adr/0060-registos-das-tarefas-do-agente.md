---
status: proposta
date: 2026-11-24
---

# ADR-0060: Registos das tarefas do agente

## Contexto e problema

Cada tarefa do agente precisa de um registo próprio para rastreabilidade.

## Fatores de decisão

* tudo sobre uma tarefa num sítio
* registo partilhado no Git

## Opções consideradas

* Só logs gerais
* Pasta por tarefa
* + custo e tempo
* + resumo no PR/commit
* + transcrição completa

## Resultado da decisão

Opção escolhida: «+ resumo no PR/commit», porque partilha a rastreabilidade através do Git.

```
.harness/tasks/<id>/
├── tarefa.json      # pedido, agente, branch, estado final, tentativas, motivo de paragem, custo e duração por tentativa
├── tentativa-1.log  # ações do agente e resultado do check
└── resumo.md        # resumo legível
```

- O custo e a duração vêm da saída estruturada do agente.
- O resumo, incluindo custo e duração, é também usado no corpo do PR; os trailers dos commits identificam a tarefa.
- O `tarefa.json` é a base de `harness task --list`.

**Justificação.** Toda a informação de uma tarefa fica num só lugar, legível por pessoas e por programas. Ao ir para o PR, o registo fica partilhado com a equipa através do Git.

### Consequências

* Bom, porque base do `harness task --list`

Com uma subscrição, o custo reportado é uma estimativa e não um valor cobrado. Sem repositório remoto, o registo fica apenas local. A transcrição completa da conversa não é guardada.

### Confirmação

Teste com agente simulado produz `tarefa.json`.

## Prós e contras das opções

### Só logs gerais

* Bom, porque nada novo
* Mau, porque informação misturada

### Pasta por tarefa

* Bom, porque tudo num sítio
* Mau, porque só local

### + custo e tempo

* Bom, porque base para limites
* Mau, porque custo estimado com subscrição

### + resumo no PR/commit (escolhida)

* Bom, porque rastreabilidade partilhada
* Mau, porque sem GitHub fica local

### + transcrição completa

* Bom, porque detalhe máximo
* Mau, porque ficheiros grandes e possivelmente sensíveis

## Mais informação

* Decisão n.º 52 do plano de decisões ([roadmap](../../roadmap.md)).
