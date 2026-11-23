# ADR-0031: Atualização de dependências

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 29

## Contexto

As dependências ficam desatualizadas e acumulam bugs e falhas de segurança conhecidas. A [ADR-0011](0011-versoes-das-dependencias-para-utilizadores.md) trata de testar versões novas na CI; esta trata de propor as atualizações de forma rastreável.

## Opções consideradas

- atualização manual
- Dependabot
- Renovate
- Dependabot com agrupamento
- **Dependabot com agrupamento, também nos projetos gerados, incluindo GitHub Actions e imagem Docker**

## Decisão

- `.github/dependabot.yml` neste repositório e gerado pela harness em cada projeto.
- Ecossistemas vigiados: Maven (projetos gerados), uv/pip (harness), `github-actions` e `docker` (imagem base do `Dockerfile`).
- Atualizações patch e minor agrupadas num PR semanal; atualizações major em PRs separados.
- Alertas de segurança do GitHub ativos.

## Justificação

O Dependabot é nativo do GitHub e configura-se em YAML. Agrupar reduz o ruído e deixa em destaque as atualizações major, que segundo o SemVer podem partir compatibilidade. Incluir Actions e imagem base cobre toda a cadeia de fornecimento, não só as bibliotecas.

## Consequências

- A garantia de que uma atualização não parte nada vem da CI do PR (`harness check`); vale tanto quanto os testes e a análise estática.
- Se um PR agrupado falhar, é preciso identificar qual das atualizações causou a falha.
