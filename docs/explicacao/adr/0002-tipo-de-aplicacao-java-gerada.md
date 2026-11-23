---
status: proposta
date: 2026-11-23
---

# ADR-0002: Tipo de aplicação Java gerada

## Contexto e problema

O projeto gerado precisa de código de exemplo para haver o que compilar, testar e analisar. O que é avaliado é a harness, não a aplicação.

## Fatores de decisão

* exemplo pequeno e fácil de explicar
* permitir entrega contínua
* familiaridade da equipa

## Opções consideradas

* Programa de terminal simples
* API REST com Spring Boot
* API leve com Javalin
* Biblioteca
* Vários templates à escolha

## Resultado da decisão

Opção escolhida: «Programa de terminal simples», porque é o exemplo mais simples de explicar e a avaliação incide na harness.

Programa de terminal simples; template web com Javalin como extensão opcional.

**Justificação.** O que é avaliado é a harness, não a aplicação. O exemplo deve ser pequeno e fácil de explicar, e o tipo de programa já é conhecido dos guiões.

### Consequências

* Bom, porque templates simples
* Mau, porque CD limitado a entrega contínua; template web (Javalin) fica como extra

O CD é **entrega contínua** (publicar o `.jar`), não deployment contínuo. O enunciado diz "quando aplicável", e para um programa de terminal não há onde fazer deployment.

### Confirmação

O projeto gerado compila, os testes passam e o artefacto é publicado numa release.

## Prós e contras das opções

### Programa de terminal simples (escolhida)

* Bom, porque mesmo tipo de programa dos guiões
* Bom, porque pouco código
* Mau, porque sem deployment real: o CD fica entrega de um artefacto

### API REST com Spring Boot

* Bom, porque permite deployment real
* Bom, porque framework mais usada
* Mau, porque pesado, muita configuração implícita para explicar
* Mau, porque builds lentas

### API leve com Javalin

* Bom, porque deployment real com pouco código
* Mau, porque menos conhecida que o Spring

### Biblioteca

* Bom, porque ideal para testes e análise estática
* Mau, porque nada para mostrar a correr numa demonstração

### Vários templates à escolha

* Bom, porque flexível
* Mau, porque multiplica o trabalho de manutenção e teste

## Mais informação

* Decisão n.º 1b do plano de decisões ([roadmap](../../roadmap.md)).
