# ADR-0044: Comportamento do harness check

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 37

## Contexto

O `harness check` executa vários passos (formatação, análise estática, compilação, testes, cobertura). Alguns dependem de outros: os testes precisam do código compilado e a cobertura precisa dos testes. O agente corrige com base nos erros de cada execução, por isso importa quantos erros reais vê de cada vez.

## Opções consideradas

- parar no primeiro erro
- correr tudo e mostrar todos os erros
- parar no primeiro erro, ordenando do mais barato para o mais caro
- **correr os passos independentes e saltar os que dependem de um passo falhado**
- **o anterior + modos `--fast`, `--step` e saída `--json`**

## Decisão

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

## Justificação

Mostra todos os erros reais numa execução, sem falhas em cascata, o que reduz o número de tentativas do agente. O mesmo comando serve pessoas, hooks, CI e agente. A duração por passo apoia o diagnóstico.

## Consequências

Mais modos para implementar e testar. As dependências declaradas em cada `pack.yaml` têm de estar corretas.
