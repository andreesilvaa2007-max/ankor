# ADR-0051: Logs e modos verbose e debug

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 43

## Contexto

Quando um comando falha, a mensagem para quem usa deve ser clara e indicar a correção, mas para diagnosticar um defeito é precisa informação completa: comandos executados, a sua saída e o traceback.

## Opções consideradas

- só a saída normal
- `--verbose` com comandos executados e respetiva saída
- o anterior + ficheiro de log por execução
- o anterior + `--debug` com traceback
- **o anterior, implementado com o módulo `logging` e níveis configuráveis**

## Decisão

- Logs com o módulo `logging` do Python, com os níveis `DEBUG`, `INFO`, `WARNING` e `ERROR`, e `RichHandler` na consola.
- `--verbose` ativa o nível `DEBUG` na consola: cada comando externo e a sua saída.
- `--debug` mostra o traceback completo em vez da mensagem amigável.
- A variável de ambiente `HARNESS_LOG_LEVEL` define o nível sem opções na linha de comandos (útil para agentes e CI).
- Cada execução grava sempre um log completo em `.harness/logs/<data>-<comando>.log`; a pasta está no `.gitignore` e guardam-se os 20 mais recentes. As mensagens de erro indicam o ficheiro de log.

## Justificação

Mensagens claras por defeito e informação completa disponível depois do erro, sem ter de o reproduzir. É a forma padrão de registar eventos em Python.

## Consequências

É preciso rodar os ficheiros de log. Os conceitos de níveis e handlers têm de ser explicados.
