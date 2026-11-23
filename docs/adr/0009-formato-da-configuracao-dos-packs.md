# ADR-0009: Formato da configuração dos packs

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 8

## Contexto

É preciso decidir: formato da configuração dos packs.

## Opções consideradas

- **YAML**
- TOML (vem com o Python)
- JSON
- ficheiro Python
- TOML com validação

## Decisão

YAML (`pack.yaml`) com validação ao carregar; ler **sempre** com `yaml.safe_load`.

## Justificação

É o formato que a equipa conhece, e o mesmo do GitHub Actions, do Compose e do pre-commit.

## Consequências

Dependência PyYAML. `yaml.load` pode construir objetos Python arbitrários (risco de execução de código), por isso usa-se `safe_load`. As armadilhas do YAML (ex.: `no` → `false`) são apanhadas pela validação.
