---
status: proposta
date: 2026-11-23
---

# ADR-0020: Docker Compose

## Contexto e problema

O Dockerfile define o que está na imagem (build time); a configuração de execução (pastas montadas, volumes, limites) pode ficar no código da harness ou num `compose.yaml` do projeto.

## Fatores de decisão

* configuração visível e versionada no projeto
* correr sem a harness
* preparar template web

## Opções consideradas

* Só Dockerfile + `docker run` no código
* `compose.yaml` por projeto
* Compose só no template web
* Compose por projeto + base de dados no template web

## Resultado da decisão

Opção escolhida: «Compose por projeto + base de dados no template web», porque a configuração de execução fica declarada no projeto, coerente com o resto das decisões.

Cada projeto tem `compose.yaml` (serviço `app` construído a partir do `Dockerfile`, pasta montada, volume da cache Maven, limites). A harness usa `docker compose run --rm app …`, e o devcontainer usa o compose.

**Justificação.** A configuração de execução fica declarada no projeto em vez de escondida no código da harness; qualquer pessoa corre os testes sem a harness. É coerente com "a configuração vive no projeto".

### Consequências

* Bom, porque `docker compose run --rm app …` funciona sem a harness

### Confirmação

A harness usa `docker compose` em todos os comandos que correm no contentor.

## Prós e contras das opções

### Só Dockerfile + `docker run` no código

* Bom, porque menos um ficheiro
* Mau, porque configuração escondida no código da harness

### `compose.yaml` por projeto

* Bom, porque configuração visível
* Mau, porque mais um conceito

### Compose só no template web

* Bom, porque usa onde traz mais valor
* Mau, porque dois modelos diferentes

### Compose por projeto + base de dados no template web (escolhida)

* Bom, porque coerente: todos os projetos funcionam igual
* Mau, porque um serviço só parece excessivo

## Mais informação

* Decisão n.º 17 do plano de decisões ([roadmap](../../roadmap.md)).
