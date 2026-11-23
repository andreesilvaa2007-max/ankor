# ADR-0034: Quem escreve os testes

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 30b

## Contexto

A harness verifica que os testes existem e são bons, mas não quem os escreve. Um risco conhecido dos agentes é "resolver" um teste que falha apagando-o, enfraquecendo-o, alterando o valor esperado ou desativando-o; o `harness check` fica verde e o defeito continua.

## Opções consideradas

- **quem escreve o código escreve os testes, sem restrições**
- TDD com papéis: a pessoa escreve os testes, o agente o código
- o agente só pode acrescentar testes; alterar ou apagar testes existentes faz o `check` falhar
- o anterior, com exceção `--allow-test-changes` e destaque no PR
- o anterior, com a regra no `AGENTS.md` e destaque também nos PRs de pessoas

## Decisão

Por agora, quem escreve o código (pessoa ou agente) escreve os testes. O `AGENTS.md` e o `CONTRIBUTING.md` indicam que código novo precisa de testes novos. A decisão poderá ser reavaliada.

## Justificação

É a opção mais simples e corresponde à prática habitual.

## Consequências

Nada impede automaticamente que um agente enfraqueça testes para os fazer passar; a proteção depende da revisão humana do PR. Fica registado como limitação.
