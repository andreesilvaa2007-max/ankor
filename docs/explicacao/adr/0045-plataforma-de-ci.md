---
status: proposta
date: 2026-11-24
---

# ADR-0045: Plataforma de CI

## Contexto e problema

O repositório está no GitHub, que fornece Dependabot, Releases e GHCR.

## Fatores de decisão

* integração
* CI igual ao local

## Opções consideradas

* GitHub Actions
* GitLab CI
* Jenkins
* CircleCI/outras
* GitHub Actions com workflows finos

## Resultado da decisão

Opção escolhida: «GitHub Actions com workflows finos», porque integração nativa e lógica na harness, não no YAML.

GitHub Actions. Os workflows limitam-se a preparar o ambiente (checkout, uv, Docker) e a chamar comandos da harness; não contêm lógica de verificação própria.

**Justificação.** Integração nativa com o resto do ecossistema GitHub. Como a lógica está na harness, a CI executa exatamente as mesmas verificações que se correm localmente, e mudar de plataforma exigiria apenas reescrever os invólucros.

### Consequências

* Mau, porque minutos limitados em privado

Dependência do GitHub. Em repositórios privados, os minutos de CI são limitados.

### Confirmação

Workflows só chamam comandos da harness.

## Prós e contras das opções

### GitHub Actions

* Bom, porque integrado, dado no Guião 4
* Mau, porque dependência do GitHub

### GitLab CI

* Bom, porque poderosa
* Mau, porque mudar de plataforma

### Jenkins

* Bom, porque clássica, self-hosted
* Mau, porque servidor para manter

### CircleCI/outras

* Bom, porque rápidas
* Mau, porque conta externa sem vantagem

### GitHub Actions com workflows finos (escolhida)

* Bom, porque CI faz exatamente o mesmo que localmente; fácil mudar de plataforma

## Mais informação

* Decisão n.º 38a do plano de decisões ([roadmap](../../roadmap.md)).
