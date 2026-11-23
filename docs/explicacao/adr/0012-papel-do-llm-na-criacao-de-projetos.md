# ADR-0012: Papel do LLM na criação de projetos

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 11a

## Contexto

porque não gerar os ficheiros com um LLM a partir de documentação?

## Opções consideradas

- só templates
- LLM gera tudo
- **templates + LLM personaliza depois**
- LLM só nos ajuda a escrever templates
- **LLM gera rascunhos de packs novos**

## Decisão

Templates geram sempre a base; `harness new … --describe "…"` (opcional) chama `harness task` para criar o código inicial do domínio; `harness pack create <lang>` gera um rascunho de pack, validado (Pydantic + check) e revisto por um humano (extra, depois do núcleo).

## Justificação

A base tem de ser determinística, reprodutível e testável. "Não faz sentido o vigilante ser tão imprevisível como quem ele vigia." O LLM entra onde a flexibilidade compensa, e sempre verificado.

## Consequências

Os passos com LLM não são reprodutíveis, mas são opcionais e revistos.
