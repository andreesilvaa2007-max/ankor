---
status: proposta
date: 2026-11-23
---

# ADR-0009: Formato da configuração dos packs

## Contexto e problema

Cada pack é descrito por um ficheiro de configuração lido pela harness.

## Fatores de decisão

* familiaridade da equipa
* segurança na leitura
* erros claros

## Opções consideradas

* YAML
* TOML
* JSON
* Ficheiro Python
* TOML com validação

## Resultado da decisão

Opção escolhida: «YAML», porque é o formato que a equipa conhece e o mesmo das outras ferramentas usadas.

YAML (`pack.yaml`) com validação ao carregar; ler **sempre** com `yaml.safe_load`.

**Justificação.** É o formato que a equipa conhece, e o mesmo do GitHub Actions, do Compose e do pre-commit.

### Consequências

* Bom, porque validação apanha as armadilhas do YAML
* Mau, porque mais uma dependência

Dependência PyYAML. `yaml.load` pode construir objetos Python arbitrários (risco de execução de código), por isso usa-se `safe_load`. As armadilhas do YAML (ex.: `no` → `false`) são apanhadas pela validação.

### Confirmação

Leitura sempre com `yaml.safe_load` (verificado pelas regras de segurança do ruff).

## Prós e contras das opções

### YAML (escolhida)

* Bom, porque conhecido da equipa e usado por GitHub Actions, Compose e pre-commit
* Mau, porque dependência PyYAML
* Mau, porque armadilhas (`no` → `false`, indentação)

### TOML

* Bom, porque incluído no Python (`tomllib`), coerente com `pyproject.toml`
* Mau, porque menos elegante com estruturas aninhadas

### JSON

* Bom, porque incluído no Python
* Mau, porque sem comentários, incómodo de escrever

### Ficheiro Python

* Bom, porque flexível
* Mau, porque um pack poderia executar código arbitrário

### TOML com validação

* Bom, porque sem dependências e com erros claros
* Mau, porque formato menos familiar para a equipa

## Mais informação

* Decisão n.º 8 do plano de decisões ([roadmap](../../roadmap.md)).
