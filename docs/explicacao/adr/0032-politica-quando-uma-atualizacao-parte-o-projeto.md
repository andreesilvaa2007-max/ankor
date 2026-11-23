---
status: proposta
date: 2026-11-24
---

# ADR-0032: Política quando uma atualização parte o projeto

## Contexto e problema

A CI impede que uma atualização partida chegue à `main`, mas o problema tem de ser resolvido.

## Fatores de decisão

* processo claro
* usar o agente onde ajuda
* nada esquecido

## Opções consideradas

* Pessoa corrige no PR
* Ignorar a versão + issue
* Agente corrige (`harness task --branch`)
* Dividir PRs agrupados
* Política combinada por etapas

## Resultado da decisão

Opção escolhida: «Política combinada por etapas», porque dá um processo claro a pessoas e agentes e mantém o humano no fim.

1. Se um PR agrupado falhar, dividir até encontrar a atualização que causa a falha.
2. Tentar o agente: `harness task "<descrição do problema>" --branch <branch do Dependabot>`.
3. Se não resolver, uma pessoa corrige no próprio PR, com base no changelog ou guia de migração da dependência.
4. Em último caso, `@dependabot ignore …` e abrir uma issue.

A política fica escrita no `CONTRIBUTING.md` e no `AGENTS.md`. Aplica-se aos projetos gerados e a este repositório; aqui, o passo 2 depende de a harness gerir o próprio repositório (decisão 63 do plano), e caso contrário é feito abrindo o agente diretamente.

**Justificação.** Dá um processo claro a pessoas e agentes. O agente é usado onde costuma ser útil (adaptações repetitivas a uma API nova) e a revisão humana mantém-se no fim. Nenhum problema fica esquecido.

### Consequências

* Mau, porque `harness task` precisa de `--branch`

O `harness task` precisa da opção `--branch` para trabalhar sobre uma branch existente.

### Confirmação

Política no `CONTRIBUTING.md` e no `AGENTS.md`.

## Prós e contras das opções

### Pessoa corrige no PR

* Bom, porque tudo num PR
* Mau, porque depende de tempo

### Ignorar a versão + issue

* Bom, porque não bloqueia
* Mau, porque dependência desatualizada

### Agente corrige (`harness task --branch`)

* Bom, porque bom uso do agente em migrações
* Mau, porque pode falhar em migrações complexas

### Dividir PRs agrupados

* Bom, porque encontra o culpado
* Mau, porque só diagnóstico

### Política combinada por etapas (escolhida)

* Bom, porque dividir → agente → pessoa → ignorar + issue
* Mau, porque várias etapas a documentar

## Mais informação

* Decisão n.º 29b do plano de decisões ([roadmap](../../roadmap.md)).
