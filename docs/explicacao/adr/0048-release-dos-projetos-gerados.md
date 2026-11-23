# ADR-0048: Release dos projetos gerados

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 40

## Contexto

Uma tag `vX.Y.Z` desencadeia a release: changelog ([ADR-0026](0026-changelog.md)) e ZIP com o `.jar` e `lib/` ([ADR-0030](0030-formato-do-artefacto-java.md)). A versão aparece na tag e no `pom.xml`, e as duas podem divergir. Quem descarrega também não tem forma de verificar a integridade nem a origem do artefacto.

## Opções consideradas

- changelog + ZIP
- o anterior + ficheiro `SHA256SUMS`
- **o anterior + versão obtida da tag**
- o anterior + imagem Docker no GHCR
- **o anterior + atestação de proveniência**

## Decisão

- A release publica o changelog, o ZIP e um ficheiro `SHA256SUMS`.
- A versão vem da tag: o workflow converte `vX.Y.Z` em `X.Y.Z` e executa `./mvnw -Drevision=X.Y.Z package`. O `pom.xml` usa `${revision}` (*CI-friendly versions* do Maven), com `0.0.0-SNAPSHOT` por defeito no desenvolvimento.
- A atestação de proveniência (`actions/attest-build-provenance`) está no workflow, condicionada a `if: ${{ !github.event.repository.private }}`: corre automaticamente quando o repositório for público.

## Justificação

A tag passa a ser a única fonte da versão. Os checksums permitem verificar que o ficheiro está intacto (`sha256sum -c SHA256SUMS`). A atestação prova que o artefacto foi construído pela CI a partir de um commit concreto (`gh attestation verify`); em repositórios privados exige um plano pago, por isso fica condicionada.

## Consequências

O `pom.xml` usa `${revision}` em vez de um número fixo. Enquanto o repositório for privado, não há atestação.
