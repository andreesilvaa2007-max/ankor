# ADR-0058: Hooks do Claude Code

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 50

## Contexto

O Claude Code permite configurar hooks que correm durante a sessão do agente e cujo resultado o agente recebe: `PostToolUse` corre depois de uma ferramenta ser usada (por exemplo, editar um ficheiro) e `Stop` corre quando o agente considera ter terminado, podendo impedi-lo. São diferentes dos hooks do Git ([ADR-0043](0043-hooks-de-pre-commit.md)).

## Opções consideradas

- sem hooks
- formatar o ficheiro depois de cada edição
- o anterior + `harness check --fast` depois de cada edição
- **o anterior + `Stop` só permite terminar com o `harness check` completo a passar**
- o anterior + versão sem bloqueios nas sessões interativas

## Decisão

Na configuração do agente do `harness task` ([ADR-0057](0057-permissoes-do-agente.md)):

- **`PostToolUse`** (edições): formata o ficheiro editado e corre `harness check --fast`; os erros são devolvidos ao agente.
- **`Stop`**: corre o `harness check` completo e só permite terminar se passar.

Cada vez que o `Stop` impede o agente de terminar conta como uma tentativa no limite `max_attempts` ([ADR-0055](0055-limite-de-tentativas-e-fim-da-tarefa.md)), para haver um só limite.

## Justificação

O agente recebe feedback imediatamente após cada alteração e corrige erros mais cedo. Não consegue dar a tarefa por concluída enquanto o `check` falhar.

## Consequências

O modo `--fast` tem de ser rápido, porque cada edição espera por ele. O hook `Stop` e o ciclo de tentativas da harness têm de partilhar a contagem. As sessões interativas de pessoas não usam estes hooks.
