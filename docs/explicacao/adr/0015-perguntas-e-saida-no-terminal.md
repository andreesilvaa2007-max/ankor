---
status: proposta
date: 2026-11-23
---

# ADR-0015: Perguntas e saída no terminal

## Contexto e problema

O modo interativo faz perguntas e os comandos mostram resultados (check, doctor).

## Fatores de decisão

* robustez em qualquer terminal
* saída clara para diagnóstico

## Opções consideradas

* `click.prompt`
* questionary
* Rich
* InquirerPy
* `click.prompt` + Rich para a saída

## Resultado da decisão

Opção escolhida: «`click.prompt` + Rich para a saída», porque as perguntas são o menos importante; a clareza do `check` e do `doctor` é o que conta.

Perguntas com `click.prompt`; saída com Rich (cores, ✓/✗, tabelas, progresso). Sem emojis decorativos.

**Justificação.** Perguntas robustas em qualquer terminal (Docker, SSH, CI); saída clara do `check` e do `doctor` (diagnóstico, demo).

### Consequências

* Bom, porque símbolos ✓/✗ permitidos, sem emojis decorativos

### Confirmação

Saída verificada nos testes dos comandos.

## Prós e contras das opções

### `click.prompt`

* Bom, porque sem dependências novas, robusto
* Mau, porque visual básico

### questionary

* Bom, porque setas e seleções
* Mau, porque pode falhar em terminais sem TTY

### Rich

* Bom, porque saída rica também para resultados
* Mau, porque perguntas sem setas

### InquirerPy

* Bom, porque muito completo
* Mau, porque menos mantido, exagerado

### `click.prompt` + Rich para a saída (escolhida)

* Bom, porque perguntas robustas e resultados claros
* Mau, porque mais uma dependência

## Mais informação

* Decisão n.º 13 do plano de decisões ([roadmap](../../roadmap.md)).
