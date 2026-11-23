---
status: proposta
date: 2026-11-24
---

# ADR-0052: Profiling

## Contexto e problema

Profiling mede onde se gasta tempo/memória; benchmarking mede quanto. A duração por passo já existe no `--json`. Tema do Guião 9 (30 nov).

## Fatores de decisão

* detetar regressões de desempenho
* não escolher ferramenta antes da aula

## Opções consideradas

* Nada além do existente
* Duração por passo na saída normal
* + comparação com o histórico
* + `harness profile` (JFR/cProfile)
* + profiling da harness

## Resultado da decisão

Opção escolhida: «+ comparação com o histórico», porque deteta regressões com dados já registados; o profiling do programa espera pelo Guião 9.

- A saída do `harness check` mostra a duração de cada passo e o total.
- Cada duração é comparada com a média das últimas cinco execuções, lida dos logs ([ADR-0051](0051-logs-e-modos-verbose-e-debug.md)); aumentos significativos são assinalados como possível regressão de desempenho.
- Um comando `harness profile` será decidido mais tarde, depois de conhecidas as ferramentas usadas na unidade curricular.

```
✓ formatação           1.2s
✓ análise estática     8.4s
✓ testes              14.1s   (+6.3s face à média das últimas 5 — possível regressão)
✓ cobertura            0.9s
                      24.6s
```

**Justificação.** Deteta regressões de desempenho com pouco esforço, a partir de dados que já são registados. Adiar o profiling do programa evita escolher uma ferramenta diferente da usada nas aulas.

### Consequências

* Mau, porque profiling do programa pendente (decisão 44b)

É preciso ler os tempos das execuções anteriores. O profiling do programa dos projetos gerados fica por decidir.

### Confirmação

Saída do `check` mostra duração e aviso de regressão.

## Prós e contras das opções

### Nada além do existente

* Bom, porque zero trabalho
* Mau, porque tema da UC de fora

### Duração por passo na saída normal

* Bom, porque quase sem trabalho
* Mau, porque medição simples

### + comparação com o histórico (escolhida)

* Bom, porque deteta regressões (benchmarking contínuo)
* Mau, porque ler tempos anteriores

### + `harness profile` (JFR/cProfile)

* Bom, porque profiling real do programa
* Mau, porque ferramenta pode diferir da aula

### + profiling da harness

* Bom, porque perceber lentidão da harness
* Mau, porque pouco valor para utilizadores

## Mais informação

* Decisão n.º 44 do plano de decisões ([roadmap](../../roadmap.md)).
