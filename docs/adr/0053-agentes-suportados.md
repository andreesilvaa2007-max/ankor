# ADR-0053: Agentes suportados

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 45

## Contexto

O `harness task` tem de lançar um agente em modo automático dentro do contentor, e cada agente tem um comando e um formato de saída próprios. As instruções passivas (`AGENTS.md`) já são lidas por vários agentes ([ADR-0023](0023-como-o-agente-conhece-e-usa-a-harness.md)).

## Opções consideradas

- só Claude Code
- Claude Code e Codex
- Claude Code, Codex e OpenCode
- **adaptadores por configuração, com Claude Code implementado e testado**
- o anterior + OpenCode testado com um modelo gratuito

## Decisão

Cada agente é descrito num ficheiro `agents/<nome>.yaml`:

```yaml
name: claude
install: npm install -g @anthropic-ai/claude-code
check_installed: claude --version
headless: claude -p "{{ pedido }}" --output-format json
```

Os adaptadores são validados com Pydantic e descobertos automaticamente, como os packs. O Claude Code é implementado e testado; Codex e OpenCode são fornecidos como exemplos não testados. O agente usa-se com `harness task --agent <nome>`, sendo o valor por defeito o do `.harness.yaml`.

## Justificação

Reutiliza a arquitetura dos packs: acrescentar um agente é escrever configuração, sem alterar o núcleo. A harness não depende de um fornecedor, e apenas se declara como suportado o que foi testado.

## Consequências

Agentes com comportamentos muito diferentes podem não caber num adaptador simples. Os adaptadores de exemplo podem não funcionar e ficam documentados como limitação.
