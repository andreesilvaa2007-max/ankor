# ADR-0014: Interação do `harness new`

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 12

## Contexto

É preciso decidir: interação do `harness new`.

## Opções consideradas

- só argumentos
- só interativo
- híbrido
- só ficheiro de configuração
- **híbrido + grava as escolhas**

## Decisão

Argumentos e opções; pergunta só o que faltar; `--no-input` para a CI; grava as escolhas em `.harness.yaml` no projeto.

## Justificação

Serve principiantes e automação. O `.harness.yaml` regista como o projeto foi criado (rastreabilidade) e diz aos outros comandos qual é o pack.

## Consequências

—
