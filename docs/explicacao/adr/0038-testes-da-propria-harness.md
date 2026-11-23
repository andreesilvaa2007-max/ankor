---
status: proposta
date: 2026-11-24
---

# ADR-0038: Testes da própria harness

## Contexto e problema

A harness chama ferramentas externas; testar só com mocks não prova que as peças funcionam juntas.

## Fatores de decisão

* confiança no conjunto
* custo de CI
* sem custo de agente

## Opções consideradas

* Só unitários
* Unitários + integração
* + ponta a ponta na CI
* + snapshots
* + cobertura na harness

## Resultado da decisão

Opção escolhida: «+ ponta a ponta na CI», porque o teste ponta a ponta deteta templates partidos antes dos utilizadores.

Testes com pytest, em três níveis:

- **unitários:** os serviços externos (`services/`) são substituídos por mocks;
- **integração:** git real numa pasta temporária (`tmp_path`), sem Docker;
- **ponta a ponta, na CI:** para cada pack, `harness new demo --lang <pack> --no-input` seguido de `harness check` com Docker real.

O `harness task` é testado com o agente simulado.

**Justificação.** Os unitários e de integração são rápidos e cobrem a lógica. O teste ponta a ponta prova que templates, Dockerfile, build e verificações funcionam em conjunto e deteta templates partidos antes de chegarem a utilizadores. Usar o agente real nos testes teria custo e não seria determinístico.

### Consequências

* Bom, porque agente sempre simulado nos testes
* Mau, porque sem limiar de cobertura na harness

O teste ponta a ponta demora alguns minutos e consome minutos de CI. Não há limiar de cobertura para o código da própria harness.

### Confirmação

Workflow `ci.yml` corre os três níveis.

## Prós e contras das opções

### Só unitários

* Bom, porque rápidos
* Mau, porque não provam integração

### Unitários + integração

* Bom, porque git real em `tmp_path`
* Mau, porque Docker e Maven não testados

### + ponta a ponta na CI (escolhida)

* Bom, porque prova templates, Docker e Maven juntos
* Mau, porque minutos de CI

### + snapshots

* Bom, porque diffs claros de templates
* Mau, porque ficheiros de ouro a manter

### + cobertura na harness

* Bom, porque coerência com o que se exige
* Mau, porque mais configuração

## Mais informação

* Decisão n.º 33 do plano de decisões ([roadmap](../../roadmap.md)).
