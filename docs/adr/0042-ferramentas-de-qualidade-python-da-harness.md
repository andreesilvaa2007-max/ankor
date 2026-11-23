# ADR-0042: Ferramentas de qualidade Python da harness

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 35

## Contexto

O código Python da harness precisa de verificação estática, tal como os projetos gerados. A harness executa comandos externos (`subprocess`) e lê ficheiros YAML, duas fontes conhecidas de problemas de segurança.

## Opções consideradas

- só ruff
- ruff + mypy
- ruff + pyright
- ruff + mypy em modo strict
- **ruff + mypy + verificações de segurança**

## Decisão

- **ruff** para lint e formatação, incluindo as regras de segurança `S` (as mesmas verificações do bandit, sem ferramenta adicional).
- **mypy** para verificação de tipos, com o plugin do Pydantic.
- Configuração no `pyproject.toml`.

## Justificação

O ruff substitui várias ferramentas e é rápido. O mypy verifica os *type hints* antes da execução. As regras `S` cobrem os riscos concretos da harness: execução de comandos e leitura de YAML.

## Consequências

O código tem de ter *type hints*. Chamadas legítimas a `subprocess` sinalizadas pelas regras de segurança têm de ser justificadas explicitamente no código.
