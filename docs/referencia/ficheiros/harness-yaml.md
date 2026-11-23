# `.harness.yaml`

> **Estado:** especificação. O exemplo é ilustrativo.

## O que é

Ficheiro de configuração do projeto gerado pela harness.

## Para que serve

Regista como o projeto foi criado (versão da harness, pack, escolhas) e configura os comandos `check`, `task` e `doctor`.

## Exemplo

```yaml
# yaml-language-server: $schema=https://…/harness-yaml.schema.json
harness_version: 0.3.0
pack: java
analysis:
  profile: recomendado
coverage:
  lines: 80
  branches: 70
```

## Quem o edita

- **Depois de gerado:** Equipa (campos editáveis indicados na referência do formato).
- **O agente do `harness task` pode alterá-lo?** Não.

## Notas

Referência completa dos campos: [`../harness-yaml.md`](../harness-yaml.md).

## Ver também

- [ADR-0014](../../explicacao/adr/0014-interacao-do-harness-new.md)
- [Visão geral dos ficheiros gerados](../projeto-gerado.md)
