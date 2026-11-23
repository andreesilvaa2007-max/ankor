# `pom.xml`

> **Estado:** especificação. O exemplo é ilustrativo.

## O que é

Configuração do Maven: dependências, plugins e build do projeto Java.

## Para que serve

Define como o projeto compila, testa, mede cobertura e corre a análise estática.

## Exemplo

```xml
<!-- Gerado pela harness v0.3.0. Documentação: docs/…/pom-xml.md -->
<groupId>pt.ulisboa.fc</groupId>
<artifactId>notas</artifactId>
<version>${revision}</version>
<properties>
  <revision>0.0.0-SNAPSHOT</revision>
  <coverage.lines>0.80</coverage.lines>
  <coverage.branches>0.70</coverage.branches>
</properties>
<!-- plugins incluídos conforme analysis.tools: spotless, error-prone/nullaway, checkstyle, spotbugs… -->
```

## Quem o edita

- **Depois de gerado:** Equipa.
- **O agente do `harness task` pode alterá-lo?** Sim.

## Ver também

- [ADR-0029](../../explicacao/adr/0029-estrutura-do-projeto-java-gerado.md)
- [ADR-0035](../../explicacao/adr/0035-cobertura-de-testes.md)
- [ADR-0039](../../explicacao/adr/0039-ferramentas-de-analise-estatica-java.md)
- [ADR-0048](../../explicacao/adr/0048-release-dos-projetos-gerados.md)
- [POM reference](https://maven.apache.org/pom.html) (documentação oficial)
- [Maven CI friendly versions](https://maven.apache.org/maven-ci-friendly.html) (documentação oficial)
- [Visão geral dos ficheiros gerados](../projeto-gerado.md)
