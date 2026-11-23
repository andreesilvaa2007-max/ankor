---
status: proposta
date: 2026-11-24
---

# ADR-0053: Agentes suportados

## Contexto e problema

O `harness task` lança agentes em modo automático; cada agente tem comando próprio.

## Fatores de decisão

* sem dependência de um fornecedor
* declarar suportado só o que é testado

## Opções consideradas

* Só Claude Code
* Claude + Codex
* Claude + Codex + OpenCode
* Adaptadores `agents/<nome>.yaml`; Claude testado
* + OpenCode testado com modelo gratuito

## Resultado da decisão

Opção escolhida: «Adaptadores `agents/<nome>.yaml`; Claude testado», porque reutiliza a arquitetura dos packs e mantém a honestidade sobre o que foi testado.

Cada agente é descrito num ficheiro `agents/<nome>.yaml`:

```yaml
name: claude
install: npm install -g @anthropic-ai/claude-code
check_installed: claude --version
headless: claude -p "{{ pedido }}" --output-format json
```

Os adaptadores são validados com Pydantic e descobertos automaticamente, como os packs. O Claude Code é implementado e testado; Codex e OpenCode são fornecidos como exemplos não testados. O agente usa-se com `harness task --agent <nome>`, sendo o valor por defeito o do `.harness.yaml`.

**Justificação.** Reutiliza a arquitetura dos packs: acrescentar um agente é escrever configuração, sem alterar o núcleo. A harness não depende de um fornecedor, e apenas se declara como suportado o que foi testado.

### Consequências

* Mau, porque exemplos de Codex/OpenCode não testados (limitação)

Agentes com comportamentos muito diferentes podem não caber num adaptador simples. Os adaptadores de exemplo podem não funcionar e ficam documentados como limitação.

### Confirmação

Adaptador do Claude Code testado manualmente.

## Prós e contras das opções

### Só Claude Code

* Bom, porque testável
* Mau, porque preso a um fornecedor

### Claude + Codex

* Bom, porque dois mais conhecidos
* Mau, porque conta OpenAI para testar

### Claude + Codex + OpenCode

* Bom, porque abrangente
* Mau, porque três integrações por testar

### Adaptadores `agents/<nome>.yaml`; Claude testado (escolhida)

* Bom, porque mesma arquitetura dos packs
* Mau, porque agentes diferentes podem não caber

### + OpenCode testado com modelo gratuito

* Bom, porque prova com dois agentes, poupa o plano
* Mau, porque configuração extra

## Mais informação

* Decisão n.º 45 do plano de decisões ([roadmap](../../roadmap.md)).
