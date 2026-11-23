# ADR-0043: Hooks de pre-commit

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 36

## Contexto

Os hooks do Git correm automaticamente antes de um commit (`pre-commit`), para validar a mensagem (`commit-msg`) e antes de um push (`pre-push`). Hooks lentos levam as pessoas a saltá-los com `--no-verify`. As ferramentas Java correm dentro do contentor, não no sistema de quem desenvolve.

## Opções consideradas

- só verificações rápidas e mensagem
- o anterior + `harness check` completo no `pre-push`
- `harness check` completo em cada commit
- o anterior (rápido + push completo) + deteção de segredos
- **o anterior, gerado conforme o perfil de análise do projeto**

## Decisão

| Momento | O que corre |
|---|---|
| `pre-commit` | formatação (Spotless/ruff), espaços no fim das linhas, YAML válido, ficheiros grandes, gitleaks |
| `commit-msg` | validação de Conventional Commits |
| `pre-push` | `harness check` completo |

O `.pre-commit-config.yaml` é gerado a partir de um template `.j2` e inclui apenas as ferramentas ativas no `.harness.yaml`. As ferramentas que correm no contentor são chamadas através da harness.

## Justificação

Commits rápidos evitam que os hooks sejam saltados. Correr o `check` completo antes do push evita esperar por uma CI vermelha. O gitleaks impede que tokens (por exemplo, credenciais do agente) entrem no histórico, o que é especialmente grave num repositório que se torne público. Gerar a configuração a partir do perfil mantém-na coerente com o projeto.

## Consequências

Cada push demora o tempo de um `harness check`. O gitleaks pode ter falsos positivos. O template do pre-commit tem mais lógica.
