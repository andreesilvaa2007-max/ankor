---
status: proposta
date: 2026-11-23
---

# ADR-0016: Passos do `harness new`

## Contexto e problema

Depois de gerar os ficheiros, há vários passos possíveis: git, hooks, imagem Docker, repositório remoto e verificação.

## Fatores de decisão

* projeto pronto a trabalhar
* linha de base verde
* não perder trabalho em falhas

## Opções consideradas

* Só ficheiros
* + git init e commit
* + hooks e imagem Docker
* + GitHub opcional
* + `harness check` final

## Resultado da decisão

Opção escolhida: «+ `harness check` final», porque o agente só consegue avaliar o seu trabalho se o ponto de partida for comprovadamente verde.

Ficheiros → `git init` + commit inicial (com a versão da harness) → `pre-commit install` → `docker build` → `--github` opcional (`gh repo create`, push, proteção da `main`) → `harness check`. Cada passo é desligável (`--no-git`, `--no-docker`, `--skip-check`). Se um passo opcional falhar, avisa e não apaga o projeto.

**Justificação.** O projeto não está vazio (tem exemplo e testes). Verifica que o template não está partido e que o ambiente do utilizador funciona; estabelece uma **linha de base verde** (sem ela, o agente não consegue saber se um erro é seu); aquece a cache do Maven.

### Consequências

* Bom, porque cada passo desligável (`--no-git`, `--no-docker`, `--skip-check`)
* Bom, porque falhas em passos opcionais não apagam o projeto
* Mau, porque proteção de branches em repositórios privados pode exigir plano pago

A primeira vez é lenta. A proteção de branches em repos privados pode exigir um plano pago (confirmar o Student Pack).

### Confirmação

Teste ponta a ponta termina com `harness check` verde.

## Prós e contras das opções

### Só ficheiros

* Bom, porque simples
* Mau, porque configuração a meio

### + git init e commit

* Bom, porque histórico desde o início
* Mau, porque faltam hooks e remoto

### + hooks e imagem Docker

* Bom, porque pronto a trabalhar
* Mau, porque primeira vez lenta

### + GitHub opcional

* Bom, porque configuração de ponta a ponta
* Mau, porque requer `gh` e login

### + `harness check` final (escolhida)

* Bom, porque prova que template e ambiente funcionam; linha de base verde; aquece cache
* Mau, porque ainda mais lento na primeira vez

## Mais informação

* Decisão n.º 14 do plano de decisões ([roadmap](../../roadmap.md)).
