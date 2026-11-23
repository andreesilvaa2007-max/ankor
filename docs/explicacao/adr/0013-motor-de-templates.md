---
status: proposta
date: 2026-11-23
---

# ADR-0013: Motor de templates

## Contexto e problema

Os templates têm partes variáveis (nome, pacote, ferramentas) e alguns ficheiros usam a sintaxe `${{ }}` do GitHub Actions.

## Fatores de decisão

* poder lógico (condições, ciclos)
* evitar choques de sintaxe

## Opções consideradas

* `str.replace`
* `string.Template`
* Jinja2 em todos os ficheiros
* Copier como biblioteca
* Jinja2 só nos ficheiros `*.j2`

## Resultado da decisão

Opção escolhida: «Jinja2 só nos ficheiros `*.j2`», porque Jinja2 é o padrão e a extensão `.j2` evita choques.

Jinja2 apenas nos ficheiros `*.j2` (a extensão é removida no destino); os outros são copiados tal e qual.

**Justificação.** Jinja2 é o padrão (Ansible, cookiecutter, copier). O `.j2` evita o choque com o `${{ }}` do GitHub Actions e mostra logo que ficheiros têm variáveis. O copier faria "o trabalho por nós".

### Consequências

* Bom, porque ficheiros estáticos copiados sem alterações

### Confirmação

Teste ponta a ponta compara o projeto gerado com o esperado.

## Prós e contras das opções

### `str.replace`

* Bom, porque sem dependências
* Mau, porque sem lógica

### `string.Template`

* Bom, porque sem dependências
* Mau, porque sem lógica; choca com `$`

### Jinja2 em todos os ficheiros

* Bom, porque padrão, com lógica
* Mau, porque choca com `${{ }}`

### Copier como biblioteca

* Bom, porque muito poderoso, atualiza projetos
* Mau, porque a ferramenta faria o essencial por nós

### Jinja2 só nos ficheiros `*.j2` (escolhida)

* Bom, porque potência onde é precisa; vê-se que ficheiros têm variáveis
* Mau, porque duas regras a lembrar

## Mais informação

* Decisão n.º 11b do plano de decisões ([roadmap](../../roadmap.md)).
