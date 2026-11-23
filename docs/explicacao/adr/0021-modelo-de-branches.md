---
status: proposta
date: 2026-11-23
---

# ADR-0021: Modelo de branches

## Contexto e problema

O processo de desenvolvimento tem de ser rastreável, para a equipa e para o agente.

## Fatores de decisão

* rastreabilidade
* encaixe com entrega contínua por tags
* encaixe com o fluxo do agente

## Opções consideradas

* Trunk-based puro
* GitHub Flow
* Git Flow
* GitLab Flow
* Forking workflow
* GitHub Flow + `release/` pontual

## Resultado da decisão

Opção escolhida: «GitHub Flow», porque encaixa na entrega contínua por tags e no fluxo branch → PR do agente.

GitHub Flow: `main` sempre funcional; branches curtas tipificadas (`feat/`, `fix/`, `docs/`, `agent/`…); entrada só por PR com CI verde e revisão; versões são tags na `main`.

**Justificação.** Encaixa na entrega contínua por tags e no fluxo do agente (branch → PR). O Git Flow foi pensado para versões espaçadas mantidas em paralelo, e o próprio autor recomenda algo mais simples para software entregue continuamente. Para duas pessoas, os merges duplos são risco sem benefício.

### Consequências

* Bom, porque poucos tipos de branch

### Confirmação

Proteção da `main` (decisão adiada) e PRs com CI.

## Prós e contras das opções

### Trunk-based puro

* Bom, porque o mais simples
* Mau, porque sem revisão

### GitHub Flow (escolhida)

* Bom, porque `main` sempre funcional; PR com CI e revisão; tags para versões
* Mau, porque sem sítio para preparar versões em paralelo

### Git Flow

* Bom, porque estruturado para várias versões mantidas
* Mau, porque pesado; desaconselhado para entrega contínua; merges duplos

### GitLab Flow

* Bom, porque bom com vários ambientes
* Mau, porque sem ambientes no projeto

### Forking workflow

* Bom, porque modelo open source
* Mau, porque desnecessário numa equipa

### GitHub Flow + `release/` pontual

* Bom, porque flexibilidade
* Mau, porque complexidade sem necessidade atual

## Mais informação

* Decisão n.º 18 do plano de decisões ([roadmap](../../roadmap.md)).
