# ADR-0021: Modelo de branches

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 18

## Contexto

É preciso decidir: modelo de branches.

## Opções consideradas

- trunk-based puro
- **GitHub Flow**
- Git Flow
- GitLab Flow
- forking
- GitHub Flow + `release/` pontual

## Decisão

GitHub Flow: `main` sempre funcional; branches curtas tipificadas (`feat/`, `fix/`, `docs/`, `agent/`…); entrada só por PR com CI verde e revisão; versões são tags na `main`.

## Justificação

Encaixa na entrega contínua por tags e no fluxo do agente (branch → PR). O Git Flow foi pensado para versões espaçadas mantidas em paralelo, e o próprio autor recomenda algo mais simples para software entregue continuamente. Para duas pessoas, os merges duplos são risco sem benefício.

## Consequências

—
