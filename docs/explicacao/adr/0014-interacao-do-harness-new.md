---
status: proposta
date: 2026-11-23
---

# ADR-0014: Interação do `harness new`

## Contexto e problema

O `harness new` precisa de várias escolhas (nome, linguagem, opções) e deve servir pessoas e automação.

## Fatores de decisão

* amigável para principiantes
* automatizável na CI
* rastreabilidade das escolhas

## Opções consideradas

* Só argumentos
* Só interativo
* Híbrido
* Ficheiro de configuração
* Híbrido + grava escolhas em `.harness.yaml`

## Resultado da decisão

Opção escolhida: «Híbrido + grava escolhas em `.harness.yaml`», porque serve pessoas e automação e o `.harness.yaml` era necessário para os outros comandos.

Argumentos e opções; pergunta só o que faltar; `--no-input` para a CI; grava as escolhas em `.harness.yaml` no projeto.

**Justificação.** Serve principiantes e automação. O `.harness.yaml` regista como o projeto foi criado (rastreabilidade) e diz aos outros comandos qual é o pack.

### Consequências

* Bom, porque `--no-input` para CI
* Mau, porque dois caminhos a testar

### Confirmação

Testes com e sem `--no-input`.

## Prós e contras das opções

### Só argumentos

* Bom, porque bom para scripts
* Mau, porque obriga a ler a ajuda

### Só interativo

* Bom, porque amigável
* Mau, porque não automatizável

### Híbrido

* Bom, porque serve os dois
* Mau, porque escolhas não ficam registadas

### Ficheiro de configuração

* Bom, porque reprodutível
* Mau, porque incómodo no dia a dia

### Híbrido + grava escolhas em `.harness.yaml` (escolhida)

* Bom, porque regista como o projeto foi criado; os outros comandos sabem o pack
* Mau, porque mais um ficheiro

## Mais informação

* Decisão n.º 12 do plano de decisões ([roadmap](../../roadmap.md)).
