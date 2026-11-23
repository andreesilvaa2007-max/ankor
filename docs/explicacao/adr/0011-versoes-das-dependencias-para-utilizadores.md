---
status: proposta
date: 2026-11-23
---

# ADR-0011: Versões das dependências para utilizadores

## Contexto e problema

As dependências podem ser declaradas com mínimos, tetos ou versões exatas; o `uv.lock` fixa as versões de desenvolvimento.

## Fatores de decisão

* receber correções de segurança
* evitar que versões novas partam a harness sem aviso

## Opções consideradas

* Só mínimo
* Mínimo + teto `<MAIOR`
* Versões exatas
* Mínimo + CI semanal com versões recentes e mínimas
* Mínimo + teto + CI semanal

## Resultado da decisão

Opção escolhida: «Mínimo + CI semanal com versões recentes e mínimas», porque o mínimo diz o que é compatível, o lock diz o que foi testado e a CI semanal torna a promessa verificável.

Só mínimos (`>=`) + workflow semanal que testa com as versões mais recentes (`uv sync --upgrade`) e com as mínimas (`--resolution lowest-direct`).

**Justificação.** O mínimo diz o que é compatível e o lock diz o que foi testado. Com mínimos, os utilizadores recebem correções de segurança. A CI semanal torna a promessa verificável. Os tetos podem causar mais problemas do que resolvem.

### Consequências

* Bom, porque regressões detetadas antes dos utilizadores
* Mau, porque uma versão nova pode partir entre execuções semanais

Uma versão nova pode partir a harness entre execuções da CI semanal.

### Confirmação

Workflow semanal com `uv sync --upgrade` e `--resolution lowest-direct`.

## Prós e contras das opções

### Só mínimo

* Bom, porque padrão da comunidade
* Mau, porque uma versão nova pode partir sem aviso

### Mínimo + teto `<MAIOR`

* Bom, porque evita mudanças incompatíveis
* Mau, porque tetos bloqueiam versões que funcionariam

### Versões exatas

* Bom, porque utilizadores têm o que foi testado
* Mau, porque sem correções de segurança até nova versão

### Mínimo + CI semanal com versões recentes e mínimas (escolhida)

* Bom, porque padrão da comunidade com verificação regular
* Mau, porque mais um workflow

### Mínimo + teto + CI semanal

* Bom, porque proteção máxima
* Mau, porque problemas dos tetos

## Mais informação

* Decisão n.º 10 do plano de decisões ([roadmap](../../roadmap.md)).
