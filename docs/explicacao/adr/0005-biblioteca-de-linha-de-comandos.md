---
status: proposta
date: 2026-11-23
---

# ADR-0005: Biblioteca de linha de comandos

## Contexto e problema

A harness tem vários subcomandos com argumentos e opções, e precisa de ajuda (`--help`) gerada automaticamente.

## Fatores de decisão

* código explícito e fácil de explicar
* poucas dependências
* maturidade

## Opções consideradas

* argparse
* Click
* Typer
* Fire
* `sys.argv` à mão

## Resultado da decisão

Opção escolhida: «Click», porque é explícito, o que facilita explicar o código, e é maduro com uma única dependência.

Click.

**Justificação.** É explícito (cada argumento e opção está declarado, sem regras escondidas), maduro e estável, e é uma só dependência. O Typer é construído por cima do Click e acrescenta "magia".

### Consequências

* Bom, porque ajuda e erros consistentes
* Mau, porque mais linhas do que o Typer

É preciso perceber *decorators* (`@click.command()`).

### Confirmação

Testes dos comandos com o `CliRunner` do Click.

## Prós e contras das opções

### argparse

* Bom, porque biblioteca padrão, sem dependências
* Mau, porque verboso

### Click (escolhida)

* Bom, porque explícito: cada argumento e opção declarado
* Bom, porque maduro e estável, uma só dependência
* Mau, porque exige perceber decorators

### Typer

* Bom, porque código mais curto, ajuda colorida
* Mau, porque construído sobre o Click, mais camadas e regras implícitas

### Fire

* Bom, porque quase sem código
* Mau, porque pouco controlo, ajuda fraca

### `sys.argv` à mão

* Bom, porque sem qualquer magia
* Mau, porque reinventar ajuda, erros e opções

## Mais informação

* Decisão n.º 4 do plano de decisões ([roadmap](../../roadmap.md)).
