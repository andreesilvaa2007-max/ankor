---
status: proposta
date: 2026-11-23
---

# ADR-0018: Imagem base

## Contexto e problema

O `Dockerfile` de cada projeto parte de uma imagem base e acrescenta as ferramentas necessárias ao agente.

## Fatores de decisão

* cada linha explicável
* versão do Maven no projeto
* utilizador não-root

## Opções consideradas

* `maven:3.9-eclipse-temurin-21`
* `eclipse-temurin:21-jdk` + mvnw
* `mcr.microsoft.com/devcontainers/java:21`
* `ubuntu:24.04` e instalar tudo
* `eclipse-temurin:21-jdk` + mvnw + ferramentas nossas

## Resultado da decisão

Opção escolhida: «`eclipse-temurin:21-jdk` + mvnw + ferramentas nossas», porque cada linha é explicável e o Maven Wrapper fixa a versão do Maven no Git do projeto.

`FROM eclipse-temurin:21-jdk` + git, Node e Claude Code + utilizador não-root; o Maven vem do Maven Wrapper do projeto.

**Justificação.** Imagem oficial e pequena, cada linha explicável. A versão do Maven fica no projeto (Git), igual em todo o lado.

### Consequências

* Bom, porque `Dockerfile` gerado por projeto e editável

### Confirmação

Build da imagem no teste ponta a ponta.

## Prós e contras das opções

### `maven:3.9-eclipse-temurin-21`

* Bom, porque pronta a usar
* Mau, porque faltam ferramentas do agente

### `eclipse-temurin:21-jdk` + mvnw

* Bom, porque versão do Maven no projeto
* Mau, porque faltam ferramentas do agente

### `mcr.microsoft.com/devcontainers/java:21`

* Bom, porque feita para devcontainers
* Mau, porque grande; dependência de imagem de terceiros

### `ubuntu:24.04` e instalar tudo

* Bom, porque controlo total
* Mau, porque mais trabalho; versões do Ubuntu

### `eclipse-temurin:21-jdk` + mvnw + ferramentas nossas (escolhida)

* Bom, porque oficial e pequena; git, Node, agente e utilizador não-root acrescentados por nós
* Mau, porque um pouco mais de trabalho

## Mais informação

* Decisão n.º 16 do plano de decisões ([roadmap](../../roadmap.md)).
* **Nota:** o `Dockerfile` é gerado **por projeto** a partir do `Dockerfile.j2` do pack; cada projeto pode alterar o seu.
