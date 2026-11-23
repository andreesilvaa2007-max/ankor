# ADR-0007: Versão de Python

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 6

## Contexto

É preciso decidir: versão de python.

## Opções consideradas

- ≥3.10
- ≥3.12
- ≥3.13
- exata para todos
- **mínimo para utilizadores + exata para desenvolvimento**

## Decisão

`requires-python = ">=3.12"` + `.python-version` com a versão exata.

## Justificação

Separa "o que o utilizador precisa" (flexível) de "o ambiente exato de quem desenvolve e da CI" (reprodutível).

## Consequências

A promessa "≥3.12" tem de ser testada (matrix de versões na CI, decisão 38).
