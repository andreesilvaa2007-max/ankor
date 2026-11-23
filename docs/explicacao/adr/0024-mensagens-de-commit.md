# ADR-0024: Mensagens de commit

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 21

## Contexto

É preciso decidir: mensagens de commit.

## Opções consideradas

- livres
- regras só documentadas
- **Conventional Commits verificado**
- + changelog/versão automáticos
- **+ trailers do agente**

## Decisão

Conventional Commits (`feat`, `fix`, `docs`, `test`, `ci`, `refactor`, `chore`…), verificados por um hook `commit-msg` e na CI. Os commits do `harness task` levam `Harness-Task: <descrição>` e `Agent: <agente>`.

## Justificação

Histórico filtrável e ligado ao SemVer. Fica rastreável o que foi feito por um agente e porquê ("o uso de IA não retira responsabilidade").

## Consequências

—

## Notas

- Os trailers aplicam-se apenas aos commits feitos pelo `harness task`, não a commits feitos por pessoas.
