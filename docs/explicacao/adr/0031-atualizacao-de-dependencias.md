---
status: proposta
date: 2026-11-24
---

# ADR-0031: Atualização de dependências

## Contexto e problema

Dependências desatualizadas acumulam bugs e falhas de segurança; as atualizações devem ser propostas de forma rastreável.

## Fatores de decisão

* cobrir toda a cadeia de fornecimento
* pouco ruído

## Opções consideradas

* Manual
* Dependabot
* Renovate
* Dependabot agrupado
* Dependabot agrupado + projetos gerados + Actions + Docker

## Resultado da decisão

Opção escolhida: «Dependabot agrupado + projetos gerados + Actions + Docker», porque cobre toda a cadeia de fornecimento com uma ferramenta nativa.

- `.github/dependabot.yml` neste repositório e gerado pela harness em cada projeto.
- Ecossistemas vigiados: Maven (projetos gerados), uv/pip (harness), `github-actions` e `docker` (imagem base do `Dockerfile`).
- Atualizações patch e minor agrupadas num PR semanal; atualizações major em PRs separados.
- Alertas de segurança do GitHub ativos.

**Justificação.** O Dependabot é nativo do GitHub e configura-se em YAML. Agrupar reduz o ruído e deixa em destaque as atualizações major, que segundo o SemVer podem partir compatibilidade. Incluir Actions e imagem base cobre toda a cadeia de fornecimento, não só as bibliotecas.

### Consequências

* Bom, porque alertas de segurança ativos
* Mau, porque garantia vale tanto quanto os testes

- A garantia de que uma atualização não parte nada vem da CI do PR (`harness check`); vale tanto quanto os testes e a análise estática.
- Se um PR agrupado falhar, é preciso identificar qual das atualizações causou a falha.

### Confirmação

`dependabot.yml` presente; PRs com CI.

## Prós e contras das opções

### Manual

* Bom, porque sem ferramentas
* Mau, porque esquece-se

### Dependabot

* Bom, porque nativo do GitHub
* Mau, porque muitos PRs

### Renovate

* Bom, porque muito configurável
* Mau, porque app externa, exagerado

### Dependabot agrupado

* Bom, porque menos ruído
* Mau, porque achar o culpado num PR agrupado

### Dependabot agrupado + projetos gerados + Actions + Docker (escolhida)

* Bom, porque cobre bibliotecas, actions e imagem base
* Mau, porque mais PRs

## Mais informação

* Decisão n.º 29 do plano de decisões ([roadmap](../../roadmap.md)).
