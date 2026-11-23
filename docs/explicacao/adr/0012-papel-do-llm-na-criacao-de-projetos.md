---
status: proposta
date: 2026-11-23
---

# ADR-0012: Papel do LLM na criação de projetos

## Contexto e problema

Os ficheiros de um projeto podiam ser gerados por templates ou por um LLM a partir de documentação.

## Fatores de decisão

* base determinística, reprodutível e testável
* aproveitar o LLM onde a flexibilidade compensa

## Opções consideradas

* Só templates
* LLM gera tudo
* Templates + LLM personaliza depois (`--describe`)
* LLM só ajuda a escrever os templates
* LLM gera rascunhos de packs (`harness pack create`)

## Resultado da decisão

Opções escolhidas: «Templates + LLM personaliza depois (`--describe`)», «LLM gera rascunhos de packs (`harness pack create`)», porque a base do arnês tem de ser fiável — não faz sentido o vigilante ser tão imprevisível como quem vigia.

Templates geram sempre a base; `harness new … --describe "…"` (opcional) chama `harness task` para criar o código inicial do domínio; `harness pack create <lang>` gera um rascunho de pack, validado (Pydantic + check) e revisto por um humano (extra, depois do núcleo).

**Justificação.** A base tem de ser determinística, reprodutível e testável. "Não faz sentido o vigilante ser tão imprevisível como quem ele vigia." O LLM entra onde a flexibilidade compensa, e sempre verificado.

### Consequências

* Bom, porque o LLM é sempre verificado e revisto
* Mau, porque `pack create` fica para depois do núcleo

Os passos com LLM não são reprodutíveis, mas são opcionais e revistos.

### Confirmação

Teste ponta a ponta sem LLM gera sempre o mesmo projeto.

## Prós e contras das opções

### Só templates

* Bom, porque 100% determinístico
* Mau, porque não aproveita o LLM

### LLM gera tudo

* Bom, porque máxima flexibilidade
* Mau, porque não determinístico, pode alucinar versões, difícil de testar, lento e com custo

### Templates + LLM personaliza depois (`--describe`) (escolhida)

* Bom, porque base fiável, conteúdo inteligente opcional
* Bom, porque reutiliza `harness task`
* Mau, porque passo do LLM não reprodutível

### LLM só ajuda a escrever os templates

* Bom, porque uso responsável, produto determinístico
* Mau, porque LLM fora do produto

### LLM gera rascunhos de packs (`harness pack create`) (escolhida)

* Bom, porque liga ao guia de adicionar linguagens; resultado fixado após revisão
* Mau, porque trabalho extra

## Mais informação

* Decisão n.º 11a do plano de decisões ([roadmap](../../roadmap.md)).
