---
status: proposta
date: 2026-11-24
---

# ADR-0042: Ferramentas de qualidade Python da harness

## Contexto e problema

O código da harness executa comandos externos e lê YAML.

## Fatores de decisão

* verificar type hints
* riscos de segurança concretos

## Opções consideradas

* Só ruff
* ruff + mypy
* ruff + pyright
* ruff + mypy strict
* ruff (com regras `S`) + mypy

## Resultado da decisão

Opção escolhida: «ruff (com regras `S`) + mypy», porque cobre tipos e os riscos de `subprocess` e YAML.

- **ruff** para lint e formatação, incluindo as regras de segurança `S` (as mesmas verificações do bandit, sem ferramenta adicional).
- **mypy** para verificação de tipos, com o plugin do Pydantic.
- Configuração no `pyproject.toml`.

**Justificação.** O ruff substitui várias ferramentas e é rápido. O mypy verifica os *type hints* antes da execução. As regras `S` cobrem os riscos concretos da harness: execução de comandos e leitura de YAML.

### Consequências

* Bom, porque configuração no `pyproject.toml`

O código tem de ter *type hints*. Chamadas legítimas a `subprocess` sinalizadas pelas regras de segurança têm de ser justificadas explicitamente no código.

### Confirmação

`ci.yml` corre ruff e mypy.

## Prós e contras das opções

### Só ruff

* Bom, porque rápido
* Mau, porque sem tipos

### ruff + mypy

* Bom, porque par mais comum
* Mau, porque type hints obrigatórios

### ruff + pyright

* Bom, porque rápido, igual ao VS Code
* Mau, porque precisa de Node

### ruff + mypy strict

* Bom, porque rigor máximo
* Mau, porque mais trabalho

### ruff (com regras `S`) + mypy (escolhida)

* Bom, porque tipos + segurança sem ferramenta extra
* Mau, porque justificar `subprocess` sinalizados

## Mais informação

* Decisão n.º 35 do plano de decisões ([roadmap](../../roadmap.md)).
