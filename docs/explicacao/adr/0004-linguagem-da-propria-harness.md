---
status: proposta
date: 2026-11-23
---

# ADR-0004: Linguagem da própria harness

## Contexto e problema

A harness é uma ferramenta de linha de comandos que chama outras (git, docker, mvn) e orquestra o ciclo do agente.

## Fatores de decisão

* lógica do ciclo do agente legível e robusta
* facilidade de teste
* conhecimento da equipa

## Opções consideradas

* Bash
* Python
* Java (picocli)
* Makefile + Bash
* Misto Bash + Python

## Resultado da decisão

Opção escolhida: «Python», porque a parte complexa (orquestração do agente) é onde o Bash é fraco, e as ferramentas equivalentes são escritas em Python.

Python.

**Justificação.** A lógica do `harness task` (ciclo, erros, dados estruturados) é a parte em que o Bash é fraco. Ferramentas da mesma família (cookiecutter, copier, pre-commit) são em Python. Go/Rust dariam um binário único, mas são mais difíceis e esse ganho não importa aqui.

### Consequências

* Bom, porque comandos externos via `subprocess` com controlo de erros
* Mau, porque dependência de um interpretador, resolvida pelo uv

O utilizador precisa de Python (resolvido pelo uv, decisão 5). Os comandos externos são chamados com `subprocess`.

### Confirmação

Testes pytest da harness na CI.

## Prós e contras das opções

### Bash

* Bom, porque sem dependências, natural para colar comandos
* Mau, porque fraco em dados estruturados e tratamento de erros

### Python (escolhida)

* Bom, porque legível, bom tratamento de erros, testável com pytest
* Bom, porque convencional para ferramentas da mesma família (cookiecutter, copier, pre-commit)
* Mau, porque exige Python instalado

### Java (picocli)

* Bom, porque a harness usaria as práticas que impõe
* Mau, porque muito código para chamar comandos externos

### Makefile + Bash

* Bom, porque conhecido e simples
* Mau, porque sintaxe peculiar; argumentos desajeitados

### Misto Bash + Python

* Bom, porque cada ferramenta onde é melhor
* Mau, porque duas linguagens e uma fronteira para justificar

## Mais informação

* Decisão n.º 3 do plano de decisões ([roadmap](../../roadmap.md)).
