---
status: proposta
date: 2026-11-23
---

# ADR-0010: Validação dos packs

## Contexto e problema

Os ficheiros `pack.yaml` têm de ser validados ao carregar, com mensagens de erro claras.

## Fatores de decisão

* pouco código próprio
* erros detalhados

## Opções consideradas

* `if`s à mão
* dataclasses + função própria
* Pydantic
* JSON Schema
* Pydantic + exportar JSON Schema

## Resultado da decisão

Opção escolhida: «Pydantic», porque dá erros detalhados com pouco código e permite exportar o JSON Schema mais tarde.

Pydantic (`class Pack(BaseModel)`).

**Justificação.** É a biblioteca de validação mais usada em Python, com erros detalhados automáticos e pouco código nosso.

### Consequências

* Bom, porque o modelo documenta o formato
* Mau, porque dependência grande

Dependência grande; é preciso saber explicar que valida a partir dos type hints. Conta como "mecanismo de diagnóstico".

### Confirmação

Testes com `pack.yaml` inválidos verificam as mensagens de erro.

## Prós e contras das opções

### `if`s à mão

* Bom, porque sem dependências
* Mau, porque repetitivo e incompleto

### dataclasses + função própria

* Bom, porque sem dependências, estrutura documentada
* Mau, porque função de validação nossa

### Pydantic (escolhida)

* Bom, porque biblioteca de validação mais usada; erros automáticos
* Bom, porque exporta JSON Schema
* Mau, porque dependência grande; validação implícita a partir dos type hints

### JSON Schema

* Bom, porque padrão independente da linguagem; autocompletar no editor
* Mau, porque esquema verboso escrito à mão

### Pydantic + exportar JSON Schema

* Bom, porque validação e autocompletar
* Mau, porque passo extra de manutenção

## Mais informação

* Decisão n.º 9 do plano de decisões ([roadmap](../../roadmap.md)).
* A exportação de JSON Schema passou a ser usada pela [ADR-0061](0061-documentacao-dos-ficheiros-gerados.md).
