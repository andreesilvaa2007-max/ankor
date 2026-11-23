# `.pre-commit-config.yaml`

> **Estado:** especificação. O exemplo é ilustrativo.

## O que é

Configuração dos hooks do Git geridos pela ferramenta pre-commit.

## Para que serve

Verificações rápidas antes de cada commit, validação da mensagem e `harness check` antes do push.

## Exemplo

```yaml
# Gerado pela harness v0.3.0 conforme analysis.tools. Documentação: docs/…/pre-commit-config.md
repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v5.0.0
    hooks: [{id: trailing-whitespace}, {id: check-yaml}, {id: check-added-large-files}]
  - repo: https://github.com/gitleaks/gitleaks
    rev: v8.21.2
    hooks: [{id: gitleaks}]
  - repo: local
    hooks:
      - {id: harness-fast, name: harness check --fast, entry: harness check --fast, language: system, pass_filenames: false}
      - {id: harness-full, name: harness check, entry: harness check, language: system, pass_filenames: false, stages: [pre-push]}
```

## Quem o edita

- **Depois de gerado:** Equipa.
- **O agente do `harness task` pode alterá-lo?** Sim.

## Notas

As versões (`rev`) do exemplo são ilustrativas; o Dependabot mantém as do template atualizadas.

## Ver também

- [ADR-0043](../../explicacao/adr/0043-hooks-de-pre-commit.md)
- [pre-commit](https://pre-commit.com/) (documentação oficial)
- [Visão geral dos ficheiros gerados](../projeto-gerado.md)
