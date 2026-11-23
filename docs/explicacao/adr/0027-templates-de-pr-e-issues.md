# ADR-0027: Templates de PR e issues

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 25

## Contexto

Sem estrutura, cada PR e issue é descrito de forma diferente (ou nem é descrito), e a rastreabilidade perde-se. Os PRs abertos por agentes precisam de ser fáceis de rever.

## Opções consideradas

- nenhum template
- só template de PR
- template de PR + templates de issues em texto
- template de PR + formulários de issues (YAML)
- **template de PR + formulários de issues + PRs do agente preenchidos automaticamente**

## Decisão

- `.github/pull_request_template.md`: o que muda, porquê (issue/ADR) e como foi verificado, com checklist (`harness check`, testes, documentação/ADR).
- `.github/ISSUE_TEMPLATE/`: formulários YAML para bug (versão da harness, sistema operativo, passos para reproduzir, esperado vs obtido, saída do `harness doctor`) e para funcionalidade.
- O `harness task` preenche o template nos PRs do agente: pedido original, alterações feitas, resultado do `check` e número de tentativas.

Aplica-se a este repositório e aos projetos gerados.

## Justificação

PRs de pessoas e de agentes ficam uniformes e rastreáveis, o que facilita a revisão humana. Os relatos de bugs chegam completos e reproduzíveis, já com a saída do `doctor`.

## Consequências

Um pouco mais de trabalho no `harness task`. Com duas pessoas, as issues serão pouco usadas.
