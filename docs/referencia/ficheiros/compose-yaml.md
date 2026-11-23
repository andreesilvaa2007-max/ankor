# `compose.yaml`

> **Estado:** especificação. O exemplo é ilustrativo.

## O que é

Configuração de execução do contentor do projeto (Docker Compose).

## Para que serve

Declara no projeto como o contentor corre: pasta montada, cache do Maven, limites e credenciais do agente.

## Exemplo

```yaml
# Gerado pela harness v0.3.0 — execução do contentor. Documentação: docs/…/compose-yaml.md
services:
  app:
    build: .
    working_dir: /workspace
    volumes:
      - .:/workspace
      - ${MAVEN_CACHE:-m2}:/home/dev/.m2
      - claude-auth:/home/dev/.claude-auth
    mem_limit: 2g
volumes:
  m2:
  claude-auth:
```

## Quem o edita

- **Depois de gerado:** Equipa.
- **O agente do `harness task` pode alterá-lo?** Sim.

## Ver também

- [ADR-0020](../../explicacao/adr/0020-docker-compose.md)
- [ADR-0047](../../explicacao/adr/0047-cache-na-ci.md)
- [ADR-0056](../../explicacao/adr/0056-credenciais-do-agente-no-contentor.md)
- [Compose file reference](https://docs.docker.com/reference/compose-file/) (documentação oficial)
- [Visão geral dos ficheiros gerados](../projeto-gerado.md)
