---
status: proposta
date: 2026-11-23
---

# ADR-0003: Papel do agente

## Contexto e problema

O enunciado pede que a harness apoie um agente de desenvolvimento. Há várias formas de o integrar, desde instruções passivas até à orquestração completa de uma tarefa.

## Fatores de decisão

* o agente tem de ser central, não opcional decorativo
* verificação determinística do trabalho do agente
* revisão humana antes da `main`

## Opções consideradas

* Preparar o terreno (instruções + hooks)
* Lançar o agente na sandbox
* Orquestrar uma tarefa completa (`harness task`)
* Mini-agente próprio via API
* Agnóstica a vários agentes

## Resultado da decisão

Opção escolhida: «Orquestrar uma tarefa completa (`harness task`)», porque demonstra o ciclo completo de engenharia em torno do agente e pode ser construída em camadas (instruções → agente no contentor → orquestração).

`harness task "<descrição>"`: branch → agente em modo automático no contentor → `harness check` → se falhar, devolve os erros ao agente → commit + PR para revisão humana. Construído por camadas: instruções → agente no contentor → orquestração.

**Justificação.** Mostra o ciclo inteiro (agente → verificação → revisão humana → CI). As camadas garantem que algo funciona mesmo que falte tempo.

### Consequências

* Bom, porque o resultado do agente passa sempre por `harness check` e revisão humana
* Mau, porque o passo do agente não é reprodutível

Cada teste gasta uso do plano do Claude. O passo do agente não é reprodutível, e por isso é sempre verificado e revisto.

### Confirmação

Teste com agente simulado do ciclo branch → check → PR; um teste manual documentado com o agente real.

## Prós e contras das opções

### Preparar o terreno (instruções + hooks)

* Bom, porque simples, serve também humanos
* Mau, porque agente sem isolamento; harness não controla o uso

### Lançar o agente na sandbox

* Bom, porque agente fisicamente dentro do ambiente controlado
* Mau, porque login no contentor a configurar

### Orquestrar uma tarefa completa (`harness task`) (escolhida)

* Bom, porque mostra o ciclo agente → verificação → revisão → CI
* Bom, porque construído por camadas, degradando com segurança
* Mau, porque mais trabalho
* Mau, porque testes reais gastam uso do plano

### Mini-agente próprio via API

* Bom, porque compreensão interna de um agente
* Mau, porque muito trabalho e custo; o enunciado pede apoiar agentes existentes

### Agnóstica a vários agentes

* Bom, porque sem dependência de um fornecedor
* Mau, porque exige testar vários agentes e contas

## Mais informação

* Decisão n.º 2 do plano de decisões ([roadmap](../../roadmap.md)).
* O fim da tarefa (PR, pergunta no terminal ou branch local) foi revisto na [ADR-0055](0055-limite-de-tentativas-e-fim-da-tarefa.md): sem repositório remoto não há PR.
