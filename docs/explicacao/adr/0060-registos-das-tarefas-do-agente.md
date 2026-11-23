# ADR-0060: Registos das tarefas do agente

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 52

## Contexto

Os logs gerais ([ADR-0051](0051-logs-e-modos-verbose-e-debug.md)) misturam todos os comandos. Para rastreabilidade, cada tarefa do agente precisa de um registo próprio: o pedido, o que foi feito, quantas tentativas, quanto custou e porque terminou.

## Opções consideradas

- só os logs gerais
- uma pasta por tarefa
- o anterior + custo e duração por tentativa
- **o anterior + resumo incluído no PR e nos commits**
- o anterior + transcrição completa da conversa do agente

## Decisão

```
.harness/tasks/<id>/
├── tarefa.json      # pedido, agente, branch, estado final, tentativas, motivo de paragem, custo e duração por tentativa
├── tentativa-1.log  # ações do agente e resultado do check
└── resumo.md        # resumo legível
```

- O custo e a duração vêm da saída estruturada do agente.
- O resumo, incluindo custo e duração, é também usado no corpo do PR; os trailers dos commits identificam a tarefa.
- O `tarefa.json` é a base de `harness task --list`.

## Justificação

Toda a informação de uma tarefa fica num só lugar, legível por pessoas e por programas. Ao ir para o PR, o registo fica partilhado com a equipa através do Git.

## Consequências

Com uma subscrição, o custo reportado é uma estimativa e não um valor cobrado. Sem repositório remoto, o registo fica apenas local. A transcrição completa da conversa não é guardada.
