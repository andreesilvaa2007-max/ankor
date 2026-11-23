---
status: proposta
date: 2026-11-23
---

# ADR-0007: Versão de Python

## Contexto e problema

É preciso declarar a versão de Python suportada para quem instala e fixar a versão usada no desenvolvimento e na CI.

## Fatores de decisão

* flexibilidade para utilizadores
* reprodutibilidade para quem desenvolve

## Opções consideradas

* `>=3.10`
* `>=3.12`
* `>=3.13`
* Versão exata para todos
* Mínimo `>=3.12` + versão exata em `.python-version`

## Resultado da decisão

Opção escolhida: «Mínimo `>=3.12` + versão exata em `.python-version`», porque distingue o que é compatível do que foi testado.

`requires-python = ">=3.12"` + `.python-version` com a versão exata.

**Justificação.** Separa "o que o utilizador precisa" (flexível) de "o ambiente exato de quem desenvolve e da CI" (reprodutível).

### Consequências

* Bom, porque ambiente igual para a equipa e para a CI
* Mau, porque a promessa de compatibilidade tem de ser testada

A promessa "≥3.12" tem de ser testada (matrix de versões na CI, decisão 38).

### Confirmação

Matriz de versões de Python na CI.

## Prós e contras das opções

### `>=3.10`

* Bom, porque funciona em sistemas mais antigos
* Mau, porque perde funcionalidades e mensagens de erro recentes

### `>=3.12`

* Bom, porque versão moderna e estável
* Mau, porque sem versão exata para desenvolvimento

### `>=3.13`

* Bom, porque mais recente
* Mau, porque algumas bibliotecas demoram a suportar

### Versão exata para todos

* Bom, porque máxima reprodutibilidade
* Mau, porque impede utilizadores com outra versão patch

### Mínimo `>=3.12` + versão exata em `.python-version` (escolhida)

* Bom, porque separa compatibilidade (utilizadores) de ambiente exato (desenvolvimento/CI)
* Mau, porque dois sítios a explicar

## Mais informação

* Decisão n.º 6 do plano de decisões ([roadmap](../../roadmap.md)).
