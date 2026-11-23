# `Dockerfile`

> **Estado:** especificação. O exemplo é ilustrativo.

## O que é

Receita da imagem Docker do projeto (o que está instalado).

## Para que serve

Garante o mesmo ambiente (Java 21, git, Node, agente) para pessoas, CI e agente.

## Exemplo

```dockerfile
# Gerado pela harness v0.3.0 — imagem do projeto. Documentação: docs/…/dockerfile.md
FROM eclipse-temurin:21-jdk
RUN apt-get update && apt-get install -y --no-install-recommends git nodejs npm \
 && rm -rf /var/lib/apt/lists/*
RUN npm install -g @anthropic-ai/claude-code
RUN useradd -m dev
USER dev
WORKDIR /workspace
```

## Quem o edita

- **Depois de gerado:** Equipa.
- **O agente do `harness task` pode alterá-lo?** Sim.

## Ver também

- [ADR-0018](../../explicacao/adr/0018-imagem-base.md)
- [Dockerfile reference](https://docs.docker.com/reference/dockerfile/) (documentação oficial)
- [Visão geral dos ficheiros gerados](../projeto-gerado.md)
