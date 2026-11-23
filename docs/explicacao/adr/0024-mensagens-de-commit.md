---
status: proposta
date: 2026-11-23
---

# ADR-0024: Mensagens de commit

## Contexto e problema

As mensagens de commit são a parte mais visível da rastreabilidade, incluindo os commits do agente.

## Fatores de decisão

* histórico filtrável
* ligação ao versionamento
* identificar trabalho do agente

## Opções consideradas

* Livres
* Regras documentadas
* Conventional Commits verificado
* + changelog e versão automáticos
* + trailers do agente

## Resultado da decisão

Opções escolhidas: «Conventional Commits verificado», «+ trailers do agente», porque dá um histórico filtrável e ligado ao SemVer e regista a responsabilidade pelo trabalho do agente.

Conventional Commits (`feat`, `fix`, `docs`, `test`, `ci`, `refactor`, `chore`…), verificados por um hook `commit-msg` e na CI. Os commits do `harness task` levam `Harness-Task: <descrição>` e `Agent: <agente>`.

**Justificação.** Histórico filtrável e ligado ao SemVer. Fica rastreável o que foi feito por um agente e porquê ("o uso de IA não retira responsabilidade").

### Consequências

* Bom, porque trailers `Harness-Task:` e `Agent:`

### Confirmação

Hook `commit-msg` e verificação na CI.

## Prós e contras das opções

### Livres

* Bom, porque sem esforço
* Mau, porque histórico inútil

### Regras documentadas

* Bom, porque legível
* Mau, porque sem verificação

### Conventional Commits verificado (escolhida)

* Bom, porque filtrável; liga ao SemVer
* Mau, porque hook ocasionalmente incómodo

### + changelog e versão automáticos

* Bom, porque automação máxima
* Mau, porque mais uma ferramenta (tratado depois)

### + trailers do agente (escolhida)

* Bom, porque rastreia o que foi feito por agentes e porquê

## Mais informação

* Decisão n.º 21 do plano de decisões ([roadmap](../../roadmap.md)).
* Os trailers aplicam-se apenas aos commits feitos pelo `harness task`.
