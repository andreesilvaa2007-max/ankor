# ADR-0018: Imagem base

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 16

## Contexto

É preciso decidir: imagem base.

## Opções consideradas

- `maven:3.9-eclipse-temurin-21`
- `eclipse-temurin` + mvnw
- `mcr…/devcontainers/java:21`
- `ubuntu:24.04` e instalar tudo
- **`eclipse-temurin:21-jdk` + mvnw + ferramentas nossas**

## Decisão

`FROM eclipse-temurin:21-jdk` + git, Node e Claude Code + utilizador não-root; o Maven vem do Maven Wrapper do projeto.

## Justificação

Imagem oficial e pequena, cada linha explicável. A versão do Maven fica no projeto (Git), igual em todo o lado.

## Consequências

—

## Notas

- **Nota:** o `Dockerfile` é gerado **por projeto** a partir do `Dockerfile.j2` do pack; cada projeto pode alterar o seu.
