---
status: proposta
date: 2026-11-24
---

# ADR-0034: Quem escreve os testes

## Contexto e problema

Um agente pode "resolver" um teste que falha apagando-o ou enfraquecendo-o.

## Fatores de decisão

* simplicidade
* proteção contra testes enfraquecidos

## Opções consideradas

* Quem escreve o código escreve os testes
* TDD com papéis
* Agente só acrescenta testes
* + `--allow-test-changes`
* + regra igual para pessoas

## Resultado da decisão

Opção escolhida: «Quem escreve o código escreve os testes», porque é o mais simples; a decisão poderá ser reavaliada.

Por agora, quem escreve o código (pessoa ou agente) escreve os testes. O `AGENTS.md` e o `CONTRIBUTING.md` indicam que código novo precisa de testes novos. A decisão poderá ser reavaliada.

**Justificação.** É a opção mais simples e corresponde à prática habitual.

### Consequências

* Mau, porque proteção depende da revisão humana (limitação)

Nada impede automaticamente que um agente enfraqueça testes para os fazer passar; a proteção depende da revisão humana do PR. Fica registado como limitação.

### Confirmação

Regra no `AGENTS.md` e no `CONTRIBUTING.md`.

## Prós e contras das opções

### Quem escreve o código escreve os testes (escolhida)

* Bom, porque simples, prática habitual
* Mau, porque sem proteção automática

### TDD com papéis

* Bom, porque garantia forte
* Mau, porque mais trabalho humano

### Agente só acrescenta testes

* Bom, porque proteção automática
* Mau, porque bloqueia alterações legítimas

### + `--allow-test-changes`

* Bom, porque proteção com exceção explícita
* Mau, porque mais lógica

### + regra igual para pessoas

* Bom, porque camadas de proteção
* Mau, porque avisos podem virar ruído

## Mais informação

* Decisão n.º 30b do plano de decisões ([roadmap](../../roadmap.md)).
