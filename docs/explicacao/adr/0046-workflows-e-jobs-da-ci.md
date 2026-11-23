---
status: proposta
date: 2026-11-24
---

# ADR-0046: Workflows e jobs da CI

## Contexto e problema

Várias decisões exigem verificações na CI: matriz de Python, testes, CI semanal, perfis, commits, releases.

## Fatores de decisão

* responsabilidades claras
* sem repetição
* poupar minutos

## Opções consideradas

* Três workflows
* Um workflow com condições
* Três + action composta
* + `concurrency`
* + templates nos projetos gerados

## Resultado da decisão

Opção escolhida: «+ templates nos projetos gerados», porque organização clara, sem repetição, coerente nos projetos.

| Workflow | Gatilho | Jobs |
|---|---|---|
| `ci.yml` | PR, push na `main` | ruff + mypy; pytest em Python 3.12 e 3.13; teste ponta a ponta com o perfil `recomendado`; validação de Conventional Commits |
| `weekly.yml` | cron semanal, `workflow_dispatch` | dependências mais recentes e mínimas; teste ponta a ponta dos três perfis |
| `release.yml` | push de tag `v*` | changelog, build e publicação |

- Os passos comuns ficam numa action composta em `.github/actions/setup/`.
- `concurrency` cancela a execução anterior quando chega um push novo ao mesmo PR.
- Os projetos gerados recebem templates de `ci.yml` e `release.yml` com a mesma estrutura.

**Justificação.** Cada workflow tem uma responsabilidade clara; não há passos repetidos; poupam-se minutos de CI; a harness e os projetos seguem a mesma organização.

### Consequências

* Bom, porque `ci.yml`, `weekly.yml`, `release.yml`

Mais templates para manter e testar.

### Confirmação

Workflows presentes e verdes.

## Prós e contras das opções

### Três workflows

* Bom, porque claros
* Mau, porque passos repetidos

### Um workflow com condições

* Bom, porque um ficheiro
* Mau, porque confuso

### Três + action composta

* Bom, porque sem repetição
* Mau, porque mais um conceito

### + `concurrency`

* Bom, porque poupa minutos

### + templates nos projetos gerados (escolhida)

* Bom, porque coerência harness/projetos
* Mau, porque mais templates

## Mais informação

* Decisão n.º 38b do plano de decisões ([roadmap](../../roadmap.md)).
