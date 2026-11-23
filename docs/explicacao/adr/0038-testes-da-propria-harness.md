# ADR-0038: Testes da própria harness

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 33

## Contexto

A harness chama ferramentas externas (git, Docker Compose, o agente, o GitHub). Testar tudo com as ferramentas reais é lento, frágil ou tem custo; testar só com simulações não prova que as peças funcionam juntas.

## Opções consideradas

- só testes unitários com mocks
- unitários + integração (git real em pasta temporária)
- **unitários + integração + teste ponta a ponta na CI**
- o anterior + snapshots dos templates
- o anterior + limiar de cobertura na harness

## Decisão

Testes com pytest, em três níveis:

- **unitários:** os serviços externos (`services/`) são substituídos por mocks;
- **integração:** git real numa pasta temporária (`tmp_path`), sem Docker;
- **ponta a ponta, na CI:** para cada pack, `harness new demo --lang <pack> --no-input` seguido de `harness check` com Docker real.

O `harness task` é testado com o agente simulado.

## Justificação

Os unitários e de integração são rápidos e cobrem a lógica. O teste ponta a ponta prova que templates, Dockerfile, build e verificações funcionam em conjunto e deteta templates partidos antes de chegarem a utilizadores. Usar o agente real nos testes teria custo e não seria determinístico.

## Consequências

O teste ponta a ponta demora alguns minutos e consome minutos de CI. Não há limiar de cobertura para o código da própria harness.
