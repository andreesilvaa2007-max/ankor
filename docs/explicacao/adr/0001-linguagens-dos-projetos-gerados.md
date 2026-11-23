---
status: proposta
date: 2026-11-23
---

# ADR-0001: Linguagens dos projetos gerados

## Contexto e problema

A harness tem de gerar projetos numa ou mais linguagens. O enunciado deixa a stack em aberto, mas a unidade curricular trabalhou sobretudo com Java (Maven, JUnit, JaCoCo, NullAway, LiquidJava).

## Fatores de decisão

* cobrir os temas práticos da unidade curricular
* demonstrar que a harness é reutilizável
* manter o âmbito controlado

## Opções consideradas

* Só Java (Maven)
* Java + Python completos
* Java + JavaScript/TypeScript
* Só Python
* Java principal + estrutura modular com 2.º exemplo mínimo

## Resultado da decisão

Opção escolhida: «Java principal + estrutura modular com 2.º exemplo mínimo», porque dá profundidade nos temas da unidade curricular e prova a extensibilidade sem duplicar o trabalho.

Java (Maven) como pack principal; arquitetura por packs; 2.º exemplo mínimo em Python; guia "como adicionar uma linguagem".

**Justificação.** Java cobre todos os temas práticos da cadeira (Maven, JUnit, JaCoCo, NullAway/LiquidJava). O 2.º pack prova a reutilização sem duplicar o trabalho.

### Consequências

* Bom, porque a arquitetura por packs fica validada por um segundo exemplo
* Mau, porque o pack Python é uma limitação declarada

O pack Python fica propositadamente incompleto, o que tem de ser declarado nas limitações.

### Confirmação

O teste ponta a ponta gera um projeto de cada pack e corre `harness check`.

## Prós e contras das opções

### Só Java (Maven)

* Bom, porque cobre todos os temas práticos dados
* Bom, porque menos trabalho, mais qualidade
* Mau, porque pouco genérica: não demonstra outras linguagens

### Java + Python completos

* Bom, porque prova a reutilização com duas linguagens reais
* Mau, porque duas configurações completas para manter

### Java + JavaScript/TypeScript

* Bom, porque ecossistema muito usado em web
* Mau, porque ecossistema com muitas ferramentas concorrentes
* Mau, porque não foi dado na unidade curricular

### Só Python

* Bom, porque o mais rápido de montar
* Mau, porque perde os temas Java (Maven, NullAway, LiquidJava)

### Java principal + estrutura modular com 2.º exemplo mínimo (escolhida)

* Bom, porque reutilização demonstrada com risco próximo do "só Java"
* Bom, porque inclui guia para acrescentar linguagens
* Mau, porque o 2.º pack fica propositadamente incompleto

## Mais informação

* Decisão n.º 1a do plano de decisões ([roadmap](../../roadmap.md)).
