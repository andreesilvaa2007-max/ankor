---
status: proposta
date: 2026-11-23
---

# ADR-0023: Como o agente conhece e usa a harness

## Contexto e problema

O agente tem de saber que a harness existe, que comandos usar e como interpretar resultados.

## Fatores de decisão

* servir vários agentes
* resultados sem ambiguidade

## Opções consideradas

* `AGENTS.md` + `CLAUDE.md`
* + comandos/skills em `.claude/`
* Servidor MCP
* + saída `--json`
* Instruções + skills + `--json` (MCP como extra)

## Resultado da decisão

Opção escolhida: «Instruções + skills + `--json` (MCP como extra)», porque combina universalidade, conveniência e robustez.

`AGENTS.md` (qualquer agente) + `CLAUDE.md` com `@AGENTS.md` + comandos e skills em `.claude/` (`/check`, `/task`) + `--json` em todos os comandos. MCP como extra.

**Justificação.** As instruções servem a todos os agentes; os atalhos servem quem usa Claude Code; a saída estruturada permite ao agente (e à CI) perceber os erros sem ambiguidade.

### Consequências

* Bom, porque saída do `harness new` indica o `AGENTS.md` a ler
* Mau, porque um `CLAUDE.md` criado a meio da sessão não é garantidamente carregado

### Confirmação

Testes da saída `--json`; teste manual com Claude Code.

## Prós e contras das opções

### `AGENTS.md` + `CLAUDE.md`

* Bom, porque padrão, qualquer agente
* Mau, porque depende de o agente seguir texto

### + comandos/skills em `.claude/`

* Bom, porque atalhos para Claude Code
* Mau, porque específico de um agente

### Servidor MCP

* Bom, porque integração nativa estruturada
* Mau, porque trabalho extra significativo

### + saída `--json`

* Bom, porque robusto com pouco trabalho
* Mau, porque depende da instrução

### Instruções + skills + `--json` (MCP como extra) (escolhida)

* Bom, porque serve todos os agentes, com atalhos e saída estruturada
* Mau, porque três peças para manter

## Mais informação

* Decisão n.º 20 do plano de decisões ([roadmap](../../roadmap.md)).
* **Comportamento do `harness new`:** um `CLAUDE.md` criado a meio de uma sessão não é garantidamente carregado (o Claude Code lê-o ao arrancar; os de subpastas só quando lê ficheiros lá). Por isso a saída do `new` diz ao agente para ler `<projeto>/AGENTS.md`, e o `--json` inclui `instrucoes_agente`. Com `--describe`, o agente interno já arranca na pasta certa.
