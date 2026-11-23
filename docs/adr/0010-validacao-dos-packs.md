# ADR-0010: Validação dos packs

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 9

## Contexto

É preciso decidir: validação dos packs.

## Opções consideradas

- `if`s à mão
- dataclasses + função própria
- **Pydantic**
- JSON Schema
- Pydantic + exportar JSON Schema

## Decisão

Pydantic (`class Pack(BaseModel)`).

## Justificação

É a biblioteca de validação mais usada em Python, com erros detalhados automáticos e pouco código nosso.

## Consequências

Dependência grande; é preciso saber explicar que valida a partir dos type hints. Conta como "mecanismo de diagnóstico".
