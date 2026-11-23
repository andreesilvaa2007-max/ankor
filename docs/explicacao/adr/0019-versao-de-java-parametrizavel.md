---
status: proposta
date: 2026-11-23
---

# ADR-0019: Versão de Java parametrizável?

## Contexto e problema

O template usa Java 21 (LTS). Poderia permitir escolher outra versão na criação.

## Fatores de decisão

* testabilidade
* simplicidade

## Opções consideradas

* `--java` com lista fechada testada
* `--java` livre
* Não; Java 21 fixo

## Resultado da decisão

Opção escolhida: «Não; Java 21 fixo», porque cada versão extra teria de ser testada e algumas ferramentas podem não a suportar.

Não; Java 21 (LTS) fixo. Quem precisar de outra edita o `Dockerfile` e o `pom.xml` do seu projeto.

**Justificação.** Cada versão extra teria de ser testada (ferramentas como o NullAway podem não suportar versões antigas).

### Consequências

* Bom, porque menos combinações
* Mau, porque limitação documentada

### Confirmação

Não aplicável.

## Prós e contras das opções

### `--java` com lista fechada testada

* Bom, porque template parametrizável
* Mau, porque cada versão tem de ser testada

### `--java` livre

* Bom, porque máxima flexibilidade
* Mau, porque versões não testadas e ferramentas incompatíveis

### Não; Java 21 fixo (escolhida)

* Bom, porque um só caso a testar
* Mau, porque outras versões exigem editar o projeto

## Mais informação

* Decisão n.º 16b do plano de decisões ([roadmap](../../roadmap.md)).
