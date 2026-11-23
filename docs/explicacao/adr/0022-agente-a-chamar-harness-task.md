---
status: proposta
date: 2026-11-23
---

# ADR-0022: Agente a chamar `harness task`

## Contexto e problema

O agente da pessoa pode correr `harness task`, que lança outro agente. Riscos: recursão, custo duplicado, conflitos.

## Fatores de decisão

* permitir delegação útil
* impedir recursão

## Opções consideradas

* Proibido
* Permitido com profundidade máxima 1
* Sem restrições
* Retirar `harness task`
* Proibido + proposta em ficheiro

## Resultado da decisão

Opção escolhida: «Permitido com profundidade máxima 1», porque a pessoa fala naturalmente com o seu agente, que decide quando delegar, sem risco de recursão.

Permitido com profundidade máxima 1: a harness põe `HARNESS_TASK_DEPTH` no contentor do agente, e o `harness task` recusa se o valor for ≥ 1.

**Justificação.** A pessoa fala com o seu agente de forma natural, e ele decide quando basta `check` e quando compensa delegar (padrão orquestrador + sub-agente), sem recursão.

### Consequências

* Bom, porque `HARNESS_TASK_DEPTH` no contentor

### Confirmação

Teste: `harness task` recusa com `HARNESS_TASK_DEPTH>=1`.

## Prós e contras das opções

### Proibido

* Bom, porque simples e seguro
* Mau, porque perde orquestrador + sub-agente

### Permitido com profundidade máxima 1 (escolhida)

* Bom, porque delegação controlada
* Mau, porque mais um caso a testar; custo de dois agentes

### Sem restrições

* Bom, porque sem trabalho
* Mau, porque recursão e custo descontrolados

### Retirar `harness task`

* Bom, porque elimina o problema
* Mau, porque perde a funcionalidade central

### Proibido + proposta em ficheiro

* Bom, porque humano decide
* Mau, porque mais trabalho

## Mais informação

* Decisão n.º 19 do plano de decisões ([roadmap](../../roadmap.md)).
