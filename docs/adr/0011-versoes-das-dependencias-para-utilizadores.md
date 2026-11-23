# ADR-0011: Versões das dependências para utilizadores

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 10

## Contexto

É preciso decidir: versões das dependências para utilizadores.

## Opções consideradas

- só mínimo
- mínimo + teto `<MAIOR`
- versões exatas
- **mínimo + CI semanal**
- mínimo + teto + CI semanal

## Decisão

Só mínimos (`>=`) + workflow semanal que testa com as versões mais recentes (`uv sync --upgrade`) e com as mínimas (`--resolution lowest-direct`).

## Justificação

O mínimo diz o que é compatível e o lock diz o que foi testado. Com mínimos, os utilizadores recebem correções de segurança. A CI semanal torna a promessa verificável. Os tetos podem causar mais problemas do que resolvem.

## Consequências

Uma versão nova pode partir a harness entre execuções da CI semanal.
