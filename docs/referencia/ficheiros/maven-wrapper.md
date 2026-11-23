# `mvnw`, `mvnw.cmd`, `.mvn/wrapper/`

> **Estado:** especificação. O exemplo é ilustrativo.

## O que é

Maven Wrapper: script que descarrega e usa uma versão fixa do Maven.

## Para que serve

A versão do Maven fica no projeto (Git), igual em todo o lado.

## Exemplo

```properties
# .mvn/wrapper/maven-wrapper.properties
distributionUrl=https://repo.maven.apache.org/maven2/org/apache/maven/apache-maven/3.9.9/apache-maven-3.9.9-bin.zip
```

## Quem o edita

- **Depois de gerado:** Ninguém (atualizado pelo Dependabot ou à mão).
- **O agente do `harness task` pode alterá-lo?** Sim.

## Ver também

- [ADR-0018](../../explicacao/adr/0018-imagem-base.md)
- [Maven Wrapper](https://maven.apache.org/tools/wrapper/) (documentação oficial)
- [Visão geral dos ficheiros gerados](../projeto-gerado.md)
