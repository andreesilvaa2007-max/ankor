# ADR-0005: Biblioteca de linha de comandos

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 4

## Contexto

É preciso decidir: biblioteca de linha de comandos.

## Opções consideradas

- argparse
- **Click**
- Typer
- Fire
- `sys.argv` à mão

## Decisão

Click.

## Justificação

É explícito (cada argumento e opção está declarado, sem regras escondidas), maduro e estável, e é uma só dependência. O Typer é construído por cima do Click e acrescenta "magia".

## Consequências

É preciso perceber *decorators* (`@click.command()`).
