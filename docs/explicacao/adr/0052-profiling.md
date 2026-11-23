# ADR-0052: Profiling

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 44

## Contexto

Profiling é medir onde um programa gasta tempo e memória. Há duas coisas que interessa medir: as verificações da harness (que passos do `harness check` são lentos) e o programa dos projetos gerados. A duração de cada passo já é registada na saída `--json` do `check` ([ADR-0044](0044-comportamento-do-harness-check.md)).

## Opções consideradas

- nada além do que já existe
- duração por passo também na saída normal
- **o anterior + comparação com execuções anteriores**
- o anterior + `harness profile` para o programa do projeto (JFR em Java, `cProfile` em Python)
- o anterior + profiling da própria harness

## Decisão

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

## Justificação

Deteta regressões de desempenho com pouco esforço, a partir de dados que já são registados. Adiar o profiling do programa evita escolher uma ferramenta diferente da usada nas aulas.

## Consequências

É preciso ler os tempos das execuções anteriores. O profiling do programa dos projetos gerados fica por decidir.
