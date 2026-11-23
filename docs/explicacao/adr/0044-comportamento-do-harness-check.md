---
status: proposta
date: 2026-11-24
---

# ADR-0044: Comportamento do harness check

## Contexto e problema

O `check` tem passos com dependências; o agente corrige com base nos erros de cada execução.

## Fatores de decisão

* todos os erros reais de uma vez
* um comando para todos os usos

## Opções consideradas

* Parar no primeiro erro
* Correr tudo
* Parar no primeiro, ordenado por custo
* Independentes correm, dependentes saltados
* O anterior + `--fast`, `--step`, `--json`

## Resultado da decisão

Opção escolhida: «O anterior + `--fast`, `--step`, `--json`», porque reduz as tentativas do agente e serve todos os usos.

- Todos os passos cujas dependências passaram são executados; um passo cuja dependência falhou fica com estado `saltado`, não `falhou`.
- Cada pack declara no `pack.yaml` os passos, as dependências entre eles e se são rápidos.
- Modos:
  - `harness check` — todos os passos;
  - `harness check --fast` — só os passos rápidos (usado no hook `pre-commit`);
  - `harness check --step <nome>` — um passo;
  - `--json` — para cada passo, o estado (`ok`, `falhou`, `saltado`), a duração e os erros com ficheiro e linha.

```
✓ formatação
✗ análise estática: 3 avisos do NullAway
✗ compilação: erro em Calculadora.java:12
– testes: saltado (depende da compilação)
– cobertura: saltado (depende dos testes)
```

**Justificação.** Mostra todos os erros reais numa execução, sem falhas em cascata, o que reduz o número de tentativas do agente. O mesmo comando serve pessoas, hooks, CI e agente. A duração por passo apoia o diagnóstico.

### Consequências

* Bom, porque duração por passo
* Mau, porque dependências corretas em cada `pack.yaml`

Mais modos para implementar e testar. As dependências declaradas em cada `pack.yaml` têm de estar corretas.

### Confirmação

Testes com passos simulados a falhar.

## Prós e contras das opções

### Parar no primeiro erro

* Bom, porque falha depressa
* Mau, porque várias tentativas para erros independentes

### Correr tudo

* Bom, porque quadro completo
* Mau, porque erros em cascata

### Parar no primeiro, ordenado por custo

* Bom, porque erros triviais em segundos
* Mau, porque um erro de cada vez

### Independentes correm, dependentes saltados

* Bom, porque todos os erros reais
* Mau, porque dependências declaradas

### O anterior + `--fast`, `--step`, `--json` (escolhida)

* Bom, porque serve pessoa, hook, CI e agente
* Mau, porque mais modos a testar

## Mais informação

* Decisão n.º 37 do plano de decisões ([roadmap](../../roadmap.md)).
