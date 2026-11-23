# `.github/workflows/ci.yml`, `release.yml`

> **Estado:** especificação. O exemplo é ilustrativo.

## O que é

Workflows do GitHub Actions do projeto.

## Para que serve

`ci.yml` corre `harness check` em cada PR e push; `release.yml` publica uma versão quando se cria uma tag `v*`.

## Exemplo

```yaml
# Gerado pela harness v0.3.0. Documentação: docs/…/workflows.md
name: ci
on: [pull_request, push]
concurrency: {group: ci-${{ github.ref }}, cancel-in-progress: true}
jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: ./.github/actions/setup
      - run: harness check --json
```

## Quem o edita

- **Depois de gerado:** Equipa.
- **O agente do `harness task` pode alterá-lo?** Não.

## Ver também

- [ADR-0046](../../explicacao/adr/0046-workflows-e-jobs-da-ci.md)
- [ADR-0048](../../explicacao/adr/0048-release-dos-projetos-gerados.md)
- [GitHub Actions](https://docs.github.com/actions) (documentação oficial)
- [Visão geral dos ficheiros gerados](../projeto-gerado.md)
