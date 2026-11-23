# ADR-0019: Versão de Java parametrizável?

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 16b

## Contexto

É preciso decidir: versão de java parametrizável?.

## Opções consideradas

- `--java` com lista fechada testada
- `--java` livre
- **não**

## Decisão

Não; Java 21 (LTS) fixo. Quem precisar de outra edita o `Dockerfile` e o `pom.xml` do seu projeto.

## Justificação

Cada versão extra teria de ser testada (ferramentas como o NullAway podem não suportar versões antigas).

## Consequências

—
