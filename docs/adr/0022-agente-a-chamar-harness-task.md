# ADR-0022: Agente a chamar `harness task`

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 19

## Contexto

o agente da pessoa pode correr `harness task`, que lança outro agente. Riscos: recursão infinita, custo a dobrar, dois agentes no mesmo projeto.

## Opções consideradas

- proibido
- **profundidade máxima 1**
- sem restrições
- retirar o `harness task`
- proibido + proposta em ficheiro

## Decisão

Permitido com profundidade máxima 1: a harness põe `HARNESS_TASK_DEPTH` no contentor do agente, e o `harness task` recusa se o valor for ≥ 1.

## Justificação

A pessoa fala com o seu agente de forma natural, e ele decide quando basta `check` e quando compensa delegar (padrão orquestrador + sub-agente), sem recursão.

## Consequências

—
