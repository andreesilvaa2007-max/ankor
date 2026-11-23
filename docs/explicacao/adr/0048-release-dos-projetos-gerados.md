---
status: proposta
date: 2026-11-24
---

# ADR-0048: Release dos projetos gerados

## Contexto e problema

A versão aparece na tag e no `pom.xml`; quem descarrega não pode verificar integridade nem origem.

## Fatores de decisão

* uma fonte para a versão
* integridade
* proveniência

## Opções consideradas

* Changelog + ZIP
* + `SHA256SUMS`
* + versão da tag (`${revision}`)
* + imagem Docker
* + atestação de proveniência (quando público)

## Resultado da decisão

Opções escolhidas: «+ versão da tag (`${revision}`)», «+ atestação de proveniência (quando público)», porque a tag é a única fonte da versão e a atestação liga-se sozinha quando o repositório for público.

- A release publica o changelog, o ZIP e um ficheiro `SHA256SUMS`.
- A versão vem da tag: o workflow converte `vX.Y.Z` em `X.Y.Z` e executa `./mvnw -Drevision=X.Y.Z package`. O `pom.xml` usa `${revision}` (*CI-friendly versions* do Maven), com `0.0.0-SNAPSHOT` por defeito no desenvolvimento.
- A atestação de proveniência (`actions/attest-build-provenance`) está no workflow, condicionada a `if: ${{ !github.event.repository.private }}`: corre automaticamente quando o repositório for público.

**Justificação.** A tag passa a ser a única fonte da versão. Os checksums permitem verificar que o ficheiro está intacto (`sha256sum -c SHA256SUMS`). A atestação prova que o artefacto foi construído pela CI a partir de um commit concreto (`gh attestation verify`); em repositórios privados exige um plano pago, por isso fica condicionada.

### Consequências

* Mau, porque sem atestação enquanto privado

O `pom.xml` usa `${revision}` em vez de um número fixo. Enquanto o repositório for privado, não há atestação.

### Confirmação

`gh attestation verify` e `sha256sum -c`.

## Prós e contras das opções

### Changelog + ZIP

* Bom, porque já decidido
* Mau, porque versões podem divergir

### + `SHA256SUMS`

* Bom, porque integridade
* Mau, porque versões

### + versão da tag (`${revision}`) (escolhida)

* Bom, porque impossível dessincronizar
* Mau, porque explicar `${revision}`

### + imagem Docker

* Bom, porque sem Java
* Mau, porque grande

### + atestação de proveniência (quando público) (escolhida)

* Bom, porque prova origem na CI
* Mau, porque exige plano pago em privado

## Mais informação

* Decisão n.º 40 do plano de decisões ([roadmap](../../roadmap.md)).
