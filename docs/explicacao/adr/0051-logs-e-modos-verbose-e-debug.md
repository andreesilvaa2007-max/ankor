---
status: proposta
date: 2026-11-24
---

# ADR-0051: Logs e modos verbose e debug

## Contexto e problema

Para diagnosticar é precisa informação completa; para usar, mensagens claras.

## Fatores de decisão

* mensagens claras por defeito
* informação disponível após o erro

## Opções consideradas

* Só saída normal
* `--verbose`
* + log por execução
* + `--debug`
* + `logging` com níveis e `HARNESS_LOG_LEVEL`

## Resultado da decisão

Opção escolhida: «+ `logging` com níveis e `HARNESS_LOG_LEVEL`», porque mensagens claras e informação completa sem reproduzir o erro.

- Logs com o módulo `logging` do Python, com os níveis `DEBUG`, `INFO`, `WARNING` e `ERROR`, e `RichHandler` na consola.
- `--verbose` ativa o nível `DEBUG` na consola: cada comando externo e a sua saída.
- `--debug` mostra o traceback completo em vez da mensagem amigável.
- A variável de ambiente `HARNESS_LOG_LEVEL` define o nível sem opções na linha de comandos (útil para agentes e CI).
- Cada execução grava sempre um log completo em `.harness/logs/<data>-<comando>.log`; a pasta está no `.gitignore` e guardam-se os 20 mais recentes. As mensagens de erro indicam o ficheiro de log.

**Justificação.** Mensagens claras por defeito e informação completa disponível depois do erro, sem ter de o reproduzir. É a forma padrão de registar eventos em Python.

### Consequências

* Bom, porque mensagens de erro indicam o log

É preciso rodar os ficheiros de log. Os conceitos de níveis e handlers têm de ser explicados.

### Confirmação

Log criado em cada execução (teste).

## Prós e contras das opções

### Só saída normal

* Bom, porque simples
* Mau, porque difícil depurar

### `--verbose`

* Bom, porque ver comandos executados
* Mau, porque informação perde-se sem a opção

### + log por execução

* Bom, porque log sempre disponível
* Mau, porque rotação de logs

### + `--debug`

* Bom, porque traceback quando preciso

### + `logging` com níveis e `HARNESS_LOG_LEVEL` (escolhida)

* Bom, porque forma padrão em Python; integração Rich
* Mau, porque conceitos a explicar

## Mais informação

* Decisão n.º 43 do plano de decisões ([roadmap](../../roadmap.md)).
