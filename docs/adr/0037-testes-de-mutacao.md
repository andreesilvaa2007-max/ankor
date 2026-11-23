# ADR-0037: Testes de mutação

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 32

## Contexto

A cobertura mostra que código é executado pelos testes, mas não se os testes verificam alguma coisa. Os testes de mutação (em Java, o PIT) introduzem pequenas alterações no código e verificam se algum teste falha; a percentagem de alterações detetadas mede a qualidade dos testes. Têm um custo de tempo elevado, porque correm os testes uma vez por alteração.

## Opções consideradas

- **não usar**
- PIT opcional, sem limiar
- PIT no `harness check`, com limiar
- PIT só na CI dos PRs, com limiar
- PIT incremental na CI dos PRs, com limiar no `.harness.yaml`

## Decisão

Não são usados testes de mutação.

## Justificação

Poupa tempo de implementação e mantém o `harness check` rápido, incluindo no ciclo do agente.

## Consequências

Testes que executam código sem o verificar (incluindo testes enfraquecidos por um agente) não são detetados automaticamente. Fica registado como limitação; o passo seguinte seria PIT incremental na CI dos PRs.
