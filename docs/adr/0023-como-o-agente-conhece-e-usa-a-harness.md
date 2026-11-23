# ADR-0023: Como o agente conhece e usa a harness

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 20

## Contexto

É preciso decidir: como o agente conhece e usa a harness.

## Opções consideradas

- só `AGENTS.md`/`CLAUDE.md`
- + comandos/skills do Claude Code
- servidor MCP
- + `--json`
- **instruções + skills + `--json`**

## Decisão

`AGENTS.md` (qualquer agente) + `CLAUDE.md` com `@AGENTS.md` + comandos e skills em `.claude/` (`/check`, `/task`) + `--json` em todos os comandos. MCP como extra.

## Justificação

As instruções servem a todos os agentes; os atalhos servem quem usa Claude Code; a saída estruturada permite ao agente (e à CI) perceber os erros sem ambiguidade.

## Consequências

—

## Notas

- **Comportamento do `harness new`:** um `CLAUDE.md` criado a meio de uma sessão não é garantidamente carregado (o Claude Code lê-o ao arrancar; os de subpastas só quando lê ficheiros lá). Por isso a saída do `new` diz ao agente para ler `<projeto>/AGENTS.md`, e o `--json` inclui `instrucoes_agente`. Com `--describe`, o agente interno já arranca na pasta certa.
