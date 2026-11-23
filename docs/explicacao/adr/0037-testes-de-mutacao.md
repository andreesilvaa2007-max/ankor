---
status: proposta
date: 2026-11-24
---

# ADR-0037: Testes de mutação

## Contexto e problema

Os testes de mutação (PIT) medem se os testes detetam alterações ao código, mas são lentos.

## Fatores de decisão

* tempo de implementação
* `check` rápido

## Opções consideradas

* Não usar
* PIT opcional
* PIT no `check`
* PIT só na CI dos PRs
* PIT incremental + limiar configurável

## Resultado da decisão

Opção escolhida: «Não usar», porque poupa tempo de implementação e mantém o `check` rápido.

Não são usados testes de mutação.

**Justificação.** Poupa tempo de implementação e mantém o `harness check` rápido, incluindo no ciclo do agente.

### Consequências

* Mau, porque limitação documentada; próximo passo: PIT incremental

Testes que executam código sem o verificar (incluindo testes enfraquecidos por um agente) não são detetados automaticamente. Fica registado como limitação; o passo seguinte seria PIT incremental na CI dos PRs.

### Confirmação

Não aplicável.

## Prós e contras das opções

### Não usar (escolhida)

* Bom, porque sem custo de tempo
* Mau, porque testes sem verificações não são detetados

### PIT opcional

* Bom, porque disponível
* Mau, porque ninguém o corre

### PIT no `check`

* Bom, porque proteção máxima
* Mau, porque `check` lento, também para o agente

### PIT só na CI dos PRs

* Bom, porque ciclo local rápido
* Mau, porque local e CI diferem

### PIT incremental + limiar configurável

* Bom, porque rápido e coerente
* Mau, porque mais configuração

## Mais informação

* Decisão n.º 32 do plano de decisões ([roadmap](../../roadmap.md)).
