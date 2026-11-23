---
status: proposta
date: 2026-11-24
---

# ADR-0058: Hooks do Claude Code

## Contexto e problema

Os hooks do Claude Code correm durante a sessão e o agente vê o resultado.

## Fatores de decisão

* feedback imediato
* impedir vitória antecipada

## Opções consideradas

* Sem hooks
* Formatar após edição
* + `check --fast` após edição
* + `Stop` exige `check` completo
* + versão leve nas sessões interativas

## Resultado da decisão

Opção escolhida: «+ `Stop` exige `check` completo», porque dá feedback imediato e impede terminar com o `check` a falhar.

Na configuração do agente do `harness task` ([ADR-0057](0057-permissoes-do-agente.md)):

- **`PostToolUse`** (edições): formata o ficheiro editado e corre `harness check --fast`; os erros são devolvidos ao agente.
- **`Stop`**: corre o `harness check` completo e só permite terminar se passar.

Cada vez que o `Stop` impede o agente de terminar conta como uma tentativa no limite `max_attempts` ([ADR-0055](0055-limite-de-tentativas-e-fim-da-tarefa.md)), para haver um só limite.

**Justificação.** O agente recebe feedback imediatamente após cada alteração e corrige erros mais cedo. Não consegue dar a tarefa por concluída enquanto o `check` falhar.

### Consequências

* Bom, porque cada recusa do `Stop` conta como tentativa
* Mau, porque `--fast` tem de ser rápido

O modo `--fast` tem de ser rápido, porque cada edição espera por ele. O hook `Stop` e o ciclo de tentativas da harness têm de partilhar a contagem. As sessões interativas de pessoas não usam estes hooks.

### Confirmação

Teste do ficheiro de hooks gerado.

## Prós e contras das opções

### Sem hooks

* Bom, porque simples
* Mau, porque feedback lento

### Formatar após edição

* Bom, porque sem erros de formatação
* Mau, porque só formatação

### + `check --fast` após edição

* Bom, porque feedback mais rápido
* Mau, porque cada edição espera

### + `Stop` exige `check` completo (escolhida)

* Bom, porque agente não declara vitória com check vermelho
* Mau, porque coordenar com o limite de tentativas

### + versão leve nas sessões interativas

* Bom, porque feedback também para pessoas
* Mau, porque dois conjuntos

## Mais informação

* Decisão n.º 50 do plano de decisões ([roadmap](../../roadmap.md)).
