# ADR-0004: Linguagem da própria harness

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 3

## Contexto

É preciso decidir: linguagem da própria harness.

## Opções consideradas

- Bash
- **Python**
- Java (picocli)
- Makefile + Bash
- misto Bash + Python

## Decisão

Python.

## Justificação

A lógica do `harness task` (ciclo, erros, dados estruturados) é a parte em que o Bash é fraco. Ferramentas da mesma família (cookiecutter, copier, pre-commit) são em Python. Go/Rust dariam um binário único, mas são mais difíceis e esse ganho não importa aqui.

## Consequências

O utilizador precisa de Python (resolvido pelo uv, decisão 5). Os comandos externos são chamados com `subprocess`.
