---
status: proposta
date: 2026-11-24
---

# ADR-0062: Template das ADRs

## Contexto e problema

Formatos profissionais: Nygard (2011) e MADR (adr.github.io), que acrescenta fatores, prós e contras por opção e confirmação.

## Fatores de decisão

* registar o trade-off de cada opção
* formato reconhecido
* projetos gerados com a prática

## Opções consideradas

* Manter o formato atual
* Nygard
* MADR completo
* MADR curto
* MADR completo, também nos projetos gerados

## Resultado da decisão

Opção escolhida: «MADR completo, também nos projetos gerados», porque regista as vantagens e desvantagens de cada opção, o que se defende na discussão.

- As ADRs deste repositório usam o template MADR completo, com as secções em português e front matter com estado, data e decisores.
- As ADRs existentes são convertidas para este formato.
- Os projetos gerados incluem `docs/adr/` com o template MADR e uma primeira ADR a registar a adoção de ADRs.

**Justificação.** O MADR é amplamente usado e regista explicitamente as vantagens e desvantagens de cada opção, não apenas a escolhida. Os projetos gerados passam a registar decisões desde o início.

### Consequências

* Mau, porque ADRs mais longas

As ADRs ficam mais longas. A conversão das ADRs existentes exige trabalho.

### Confirmação

Todas as ADRs seguem o template; projetos gerados incluem `docs/adr/`.

## Prós e contras das opções

### Manter o formato atual

* Bom, porque sem trabalho
* Mau, porque sem prós e contras por opção

### Nygard

* Bom, porque original e curto
* Mau, porque sem opções

### MADR completo

* Bom, porque regista trade-offs
* Mau, porque ADRs longas

### MADR curto

* Bom, porque menos longo
* Mau, porque menos detalhe

### MADR completo, também nos projetos gerados (escolhida)

* Bom, porque projetos nascem com a prática
* Mau, porque conversão das existentes

## Mais informação

* Decisão n.º 60b do plano de decisões ([roadmap](../../roadmap.md)).
