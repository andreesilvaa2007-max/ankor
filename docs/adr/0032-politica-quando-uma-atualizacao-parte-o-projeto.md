# ADR-0032: Política quando uma atualização parte o projeto

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 29b

## Contexto

A CI no PR do Dependabot ([ADR-0031](0031-atualizacao-de-dependencias.md)) impede que uma atualização que parte o projeto chegue à `main`, mas o problema continua por resolver.

## Opções consideradas

- uma pessoa corrige no próprio PR
- fechar o PR, ignorar a versão e abrir uma issue
- o agente corrige via `harness task` na branch do Dependabot
- dividir PRs agrupados para encontrar a atualização culpada
- **política combinada, por etapas**

## Decisão

1. Se um PR agrupado falhar, dividir até encontrar a atualização que causa a falha.
2. Tentar o agente: `harness task "<descrição do problema>" --branch <branch do Dependabot>`.
3. Se não resolver, uma pessoa corrige no próprio PR, com base no changelog ou guia de migração da dependência.
4. Em último caso, `@dependabot ignore …` e abrir uma issue.

A política fica escrita no `CONTRIBUTING.md` e no `AGENTS.md`. Aplica-se aos projetos gerados e a este repositório; aqui, o passo 2 depende de a harness gerir o próprio repositório (decisão 63 do plano), e caso contrário é feito abrindo o agente diretamente.

## Justificação

Dá um processo claro a pessoas e agentes. O agente é usado onde costuma ser útil (adaptações repetitivas a uma API nova) e a revisão humana mantém-se no fim. Nenhum problema fica esquecido.

## Consequências

O `harness task` precisa da opção `--branch` para trabalhar sobre uma branch existente.
