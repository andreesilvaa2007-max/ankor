# `.github/dependabot.yml`

> **Estado:** especificação. O exemplo é ilustrativo.

## O que é

Configuração do Dependabot.

## Para que serve

Propõe atualizações de dependências Maven, GitHub Actions e imagem Docker, agrupadas semanalmente.

## Exemplo

```yaml
version: 2
updates:
  - package-ecosystem: maven
    directory: /
    schedule: {interval: weekly}
    groups:
      menores: {update-types: [minor, patch]}
  - package-ecosystem: github-actions
    directory: /
    schedule: {interval: weekly}
  - package-ecosystem: docker
    directory: /
    schedule: {interval: weekly}
```

## Quem o edita

- **Depois de gerado:** Equipa.
- **O agente do `harness task` pode alterá-lo?** Não.

## Ver também

- [ADR-0031](../../explicacao/adr/0031-atualizacao-de-dependencias.md)
- [Dependabot](https://docs.github.com/en/code-security/dependabot) (documentação oficial)
- [Visão geral dos ficheiros gerados](../projeto-gerado.md)
