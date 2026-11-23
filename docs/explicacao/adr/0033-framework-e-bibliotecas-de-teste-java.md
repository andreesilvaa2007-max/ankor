---
status: proposta
date: 2026-11-24
---

# ADR-0033: Framework e bibliotecas de teste Java

## Contexto e problema

Os projetos Java precisam de uma framework de testes e, opcionalmente, de assertions e mocks.

## Fatores de decisão

* familiaridade (Guiões 5 e 6)
* testes legíveis
* sem dependências sem uso

## Opções consideradas

* Só JUnit 5
* JUnit 5 + AssertJ
* JUnit 5 + AssertJ + Mockito
* JUnit 5 + parametrizados
* JUnit 5 + parametrizados + AssertJ; Mockito quando preciso

## Resultado da decisão

Opção escolhida: «JUnit 5 + parametrizados + AssertJ; Mockito quando preciso», porque testes legíveis com muitos casos e sem dependências sem uso.

O template inclui JUnit 5 (Jupiter), o módulo `junit-jupiter-params` e AssertJ. O teste de exemplo usa `@ParameterizedTest` e `assertThat(...)`. O Mockito não é incluído por defeito; o `AGENTS.md` indica que deve ser acrescentado quando for preciso simular dependências.

**Justificação.** O JUnit 5 é o padrão em Java. Os testes parametrizados cobrem muitos casos com pouco código. O AssertJ torna os testes legíveis e as falhas fáceis de perceber, para pessoas e para agentes. Não se incluem dependências sem uso.

### Consequências


Duas APIs a conhecer além do JUnit básico.

### Confirmação

Teste de exemplo usa `@ParameterizedTest` e `assertThat`.

## Prós e contras das opções

### Só JUnit 5

* Bom, porque já conhecido
* Mau, porque assertions básicas

### JUnit 5 + AssertJ

* Bom, porque assertions legíveis e boas mensagens
* Mau, porque mais uma API

### JUnit 5 + AssertJ + Mockito

* Bom, porque combinação mais comum
* Mau, porque Mockito sem uso no exemplo

### JUnit 5 + parametrizados

* Bom, porque muitos casos com pouco código
* Mau, porque sintaxe a explicar

### JUnit 5 + parametrizados + AssertJ; Mockito quando preciso (escolhida)

* Bom, porque equilíbrio sem dependências mortas
* Mau, porque duas APIs extra

## Mais informação

* Decisão n.º 30 do plano de decisões ([roadmap](../../roadmap.md)).
