---
status: proposta
date: 2026-11-24
---

# ADR-0043: Hooks de pre-commit

## Contexto e problema

Hooks lentos levam a `--no-verify`; as ferramentas Java correm no contentor.

## Fatores de decisão

* commits rápidos
* nada sai do PC sem verificação
* impedir segredos no histórico

## Opções consideradas

* Só rápido
* + `check` no pre-push
* `check` em cada commit
* + gitleaks
* O anterior, gerado conforme o perfil

## Resultado da decisão

Opção escolhida: «O anterior, gerado conforme o perfil», porque commits rápidos, push verificado e segredos bloqueados, coerente com o perfil.

| Momento | O que corre |
|---|---|
| `pre-commit` | formatação (Spotless/ruff), espaços no fim das linhas, YAML válido, ficheiros grandes, gitleaks |
| `commit-msg` | validação de Conventional Commits |
| `pre-push` | `harness check` completo |

O `.pre-commit-config.yaml` é gerado a partir de um template `.j2` e inclui apenas as ferramentas ativas no `.harness.yaml`. As ferramentas que correm no contentor são chamadas através da harness.

**Justificação.** Commits rápidos evitam que os hooks sejam saltados. Correr o `check` completo antes do push evita esperar por uma CI vermelha. O gitleaks impede que tokens (por exemplo, credenciais do agente) entrem no histórico, o que é especialmente grave num repositório que se torne público. Gerar a configuração a partir do perfil mantém-na coerente com o projeto.

### Consequências

* Bom, porque ferramentas no contentor chamadas via harness
* Mau, porque push espera pelo `check`

Cada push demora o tempo de um `harness check`. O gitleaks pode ter falsos positivos. O template do pre-commit tem mais lógica.

### Confirmação

Teste: projeto gerado tem hooks instalados (`harness doctor`).

## Prós e contras das opções

### Só rápido

* Bom, porque segundos
* Mau, porque testes só na CI

### + `check` no pre-push

* Bom, porque sem CI vermelha
* Mau, porque push mais lento

### `check` em cada commit

* Bom, porque garantia máxima
* Mau, porque leva a `--no-verify`

### + gitleaks

* Bom, porque bloqueia tokens
* Mau, porque falsos positivos

### O anterior, gerado conforme o perfil (escolhida)

* Bom, porque coerente com as ferramentas ativas
* Mau, porque mais lógica no template

## Mais informação

* Decisão n.º 36 do plano de decisões ([roadmap](../../roadmap.md)).
