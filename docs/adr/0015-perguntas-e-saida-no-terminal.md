# ADR-0015: Perguntas e saída no terminal

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 13

## Contexto

É preciso decidir: perguntas e saída no terminal.

## Opções consideradas

- só `click.prompt`
- questionary
- só Rich
- InquirerPy
- **`click.prompt` + Rich para a saída**

## Decisão

Perguntas com `click.prompt`; saída com Rich (cores, ✓/✗, tabelas, progresso). Sem emojis decorativos.

## Justificação

Perguntas robustas em qualquer terminal (Docker, SSH, CI); saída clara do `check` e do `doctor` (diagnóstico, demo).

## Consequências

—
