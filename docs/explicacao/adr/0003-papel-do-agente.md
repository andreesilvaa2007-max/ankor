# ADR-0003: Papel do agente

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 2

## Contexto

"a harness deve apoiar um agente de desenvolvimento".

## Opções consideradas

- só preparar o terreno (instruções + hooks)
- lançar o agente no contentor
- **orquestrar uma tarefa completa**
- mini-agente próprio via API
- agnóstica multi-agente

## Decisão

`harness task "<descrição>"`: branch → agente em modo automático no contentor → `harness check` → se falhar, devolve os erros ao agente → commit + PR para revisão humana. Construído por camadas: instruções → agente no contentor → orquestração.

## Justificação

Mostra o ciclo inteiro (agente → verificação → revisão humana → CI). As camadas garantem que algo funciona mesmo que falte tempo.

## Consequências

Cada teste gasta uso do plano do Claude. O passo do agente não é reprodutível, e por isso é sempre verificado e revisto.

## Notas

- O fim da tarefa (PR, pergunta no terminal ou branch local) foi revisto na [ADR-0055](0055-limite-de-tentativas-e-fim-da-tarefa.md): sem repositório remoto não há PR.
