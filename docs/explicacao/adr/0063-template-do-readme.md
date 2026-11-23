---
status: proposta
date: 2026-11-24
---

# ADR-0063: Template do README

## Contexto e problema

Há formatos padronizados de README: Standard Readme, makeareadme e The Good Docs Project.

## Fatores de decisão

* estrutura previsível
* coerência harness/projetos

## Opções consideradas

* Formato livre
* Standard Readme
* makeareadme
* Good Docs
* Standard Readme + versão simplificada nos projetos

## Resultado da decisão

Opção escolhida: «Standard Readme + versão simplificada nos projetos», porque estrutura reconhecida e igual entre harness e projetos.

O README deste repositório segue a especificação Standard Readme. O template do README dos projetos gerados usa uma versão simplificada da mesma estrutura.

**Justificação.** Uma estrutura reconhecida e previsível facilita a leitura. A harness e os projetos que gera seguem a mesma organização.

### Consequências


O README atual tem de ser reescrito.

### Confirmação

README segue as secções da especificação.

## Prós e contras das opções

### Formato livre

* Bom, porque sem trabalho
* Mau, porque imprevisível

### Standard Readme

* Bom, porque especificação com ordem fixa

### makeareadme

* Bom, porque amigável
* Mau, porque menos formal

### Good Docs

* Bom, porque alinhado com Diátaxis
* Mau, porque menos conhecido

### Standard Readme + versão simplificada nos projetos (escolhida)

* Bom, porque coerente
* Mau, porque reescrever o README

## Mais informação

* Decisão n.º 60c do plano de decisões ([roadmap](../../roadmap.md)).
