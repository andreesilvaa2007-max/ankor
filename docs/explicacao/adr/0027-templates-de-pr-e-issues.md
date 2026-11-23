---
status: proposta
date: 2026-11-24
---

# ADR-0027: Templates de PR e issues

## Contexto e problema

Sem estrutura, PRs e issues ficam descritos de forma inconsistente; os PRs de agentes precisam de ser fáceis de rever.

## Fatores de decisão

* uniformidade
* revisão humana eficaz
* relatos de bugs reproduzíveis

## Opções consideradas

* Nenhum
* Só template de PR
* PR + issues em texto
* PR + formulários de issues
* PR + formulários + PR do agente preenchido

## Resultado da decisão

Opção escolhida: «PR + formulários + PR do agente preenchido», porque facilita a revisão humana e torna os bugs reproduzíveis.

- `.github/pull_request_template.md`: o que muda, porquê (issue/ADR) e como foi verificado, com checklist (`harness check`, testes, documentação/ADR).
- `.github/ISSUE_TEMPLATE/`: formulários YAML para bug (versão da harness, sistema operativo, passos para reproduzir, esperado vs obtido, saída do `harness doctor`) e para funcionalidade.
- O `harness task` preenche o template nos PRs do agente: pedido original, alterações feitas, resultado do `check` e número de tentativas.

Aplica-se a este repositório e aos projetos gerados.

**Justificação.** PRs de pessoas e de agentes ficam uniformes e rastreáveis, o que facilita a revisão humana. Os relatos de bugs chegam completos e reproduzíveis, já com a saída do `doctor`.

### Consequências

* Mau, porque issues pouco usadas

Um pouco mais de trabalho no `harness task`. Com duas pessoas, as issues serão pouco usadas.

### Confirmação

PR do `harness task` usa o template (teste com agente simulado).

## Prós e contras das opções

### Nenhum

* Bom, porque zero trabalho
* Mau, porque rastreabilidade perde-se

### Só template de PR

* Bom, porque PRs uniformes
* Mau, porque issues livres

### PR + issues em texto

* Bom, porque bugs com passos
* Mau, porque pouco usado por duas pessoas

### PR + formulários de issues

* Bom, porque bugs completos, com saída do `doctor`
* Mau, porque mais trabalho

### PR + formulários + PR do agente preenchido (escolhida)

* Bom, porque PRs de pessoas e agentes uniformes
* Mau, porque trabalho no `harness task`

## Mais informação

* Decisão n.º 25 do plano de decisões ([roadmap](../../roadmap.md)).
