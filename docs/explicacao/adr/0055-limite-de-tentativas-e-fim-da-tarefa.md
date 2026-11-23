---
status: proposta
date: 2026-11-24
---

# ADR-0055: Limite de tentativas e fim da tarefa

## Contexto e problema

Sem limite, uma tarefa impossível consome recursos. Sem repositório remoto não há PR; sem pessoa, uma pergunta bloqueia.

## Fatores de decisão

* nunca bloquear nem perder trabalho
* funcionar com e sem GitHub
* poupar uso

## Opções consideradas

* Sempre PR
* Sempre pergunta no terminal
* Sempre branch local + resumo
* Híbrido conforme a situação
* + `--list`/`--clean`

## Resultado da decisão

Opção escolhida: «Híbrido conforme a situação», porque funciona com e sem remoto e com e sem pessoa, e pára quando não há progresso.

- `max_attempts` no `.harness.yaml` (por defeito 3) e `--max-attempts N` no comando.
- A tarefa pára antes do limite se a lista de erros do `harness check --json` (ficheiro e linha) for igual à da tentativa anterior.
- No fim, com sucesso ou falha:
  - **com uma pessoa a responder:** mostra `git diff --stat` e os erros restantes e pergunta se a branch é guardada, descartada, vista em detalhe ou, havendo GitHub, enviada como PR;
  - **sem ninguém a responder** (`--no-input`, chamada por um agente, sem terminal): havendo GitHub, abre um PR (em rascunho se o `check` falhou); caso contrário, guarda a branch local com um resumo em `.harness/tasks/<id>.md`.
- `harness task --list` e `--clean` são extensões opcionais.

**Justificação.** Funciona com e sem repositório remoto e com e sem uma pessoa presente, sem nunca bloquear nem perder trabalho. Parar quando não há progresso evita gastar tentativas sem efeito. Corrige a suposição da ADR-0003.

### Consequências

* Bom, porque limite configurável (defeito 3) com paragem sem progresso

Mais caminhos de execução para implementar e testar. Sem `--clean`, as branches locais de tarefas podem acumular-se.

### Confirmação

Testes com agente simulado em modo interativo e não interativo.

## Prós e contras das opções

### Sempre PR

* Bom, porque registado
* Mau, porque não funciona sem GitHub

### Sempre pergunta no terminal

* Bom, porque imediato
* Mau, porque bloqueia sem pessoa

### Sempre branch local + resumo

* Bom, porque nunca bloqueia
* Mau, porque acumulação de branches

### Híbrido conforme a situação (escolhida)

* Bom, porque funciona em todos os casos
* Mau, porque mais caminhos

### + `--list`/`--clean`

* Bom, porque resolve acumulação
* Mau, porque subcomando extra

## Mais informação

* Decisão n.º 47 do plano de decisões ([roadmap](../../roadmap.md)).
