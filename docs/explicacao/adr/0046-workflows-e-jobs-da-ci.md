# ADR-0046: Workflows e jobs da CI

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 38b

## Contexto

Várias decisões anteriores exigem verificações na CI: matriz de versões de Python ([ADR-0007](0007-versao-de-python.md)), testes da harness ([ADR-0038](0038-testes-da-propria-harness.md)), CI semanal de dependências ([ADR-0011](0011-versoes-das-dependencias-para-utilizadores.md)), perfis de análise ([ADR-0041](0041-conflitos-entre-ferramentas-e-combinacoes-testadas.md)), Conventional Commits ([ADR-0024](0024-mensagens-de-commit.md)) e releases. É preciso organizá-las.

## Opções consideradas

- três workflows separados
- um workflow com condições por gatilho
- três workflows + action composta reutilizável
- o anterior + cancelamento de execuções obsoletas
- **o anterior + templates equivalentes nos projetos gerados**

## Decisão

| Workflow | Gatilho | Jobs |
|---|---|---|
| `ci.yml` | PR, push na `main` | ruff + mypy; pytest em Python 3.12 e 3.13; teste ponta a ponta com o perfil `recomendado`; validação de Conventional Commits |
| `weekly.yml` | cron semanal, `workflow_dispatch` | dependências mais recentes e mínimas; teste ponta a ponta dos três perfis |
| `release.yml` | push de tag `v*` | changelog, build e publicação |

- Os passos comuns ficam numa action composta em `.github/actions/setup/`.
- `concurrency` cancela a execução anterior quando chega um push novo ao mesmo PR.
- Os projetos gerados recebem templates de `ci.yml` e `release.yml` com a mesma estrutura.

## Justificação

Cada workflow tem uma responsabilidade clara; não há passos repetidos; poupam-se minutos de CI; a harness e os projetos seguem a mesma organização.

## Consequências

Mais templates para manter e testar.
