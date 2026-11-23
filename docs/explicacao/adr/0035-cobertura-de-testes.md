# ADR-0035: Cobertura de testes

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 31

## Contexto

A cobertura mede que parte do código é executada pelos testes. A cobertura de ramos (os dois caminhos de cada `if`) é mais exigente do que a de linhas. Cobertura alta não prova que os testes são bons, mas mostra o que não está testado.

## Opções consideradas

- JaCoCo só a gerar relatório
- limiar de linhas de 80%
- limiares de linhas 80% e ramos 70%
- **limiares de linhas 80% e ramos 70%, configuráveis no `.harness.yaml`**
- "não descer" em relação à cobertura da `main`

## Decisão

- JaCoCo; o `harness check` falha se a cobertura de linhas for inferior a 80% ou a de ramos inferior a 70%.
- Os limiares ficam no `.harness.yaml` (`coverage.lines`, `coverage.branches`).
- O `pom.xml` usa as propriedades `${coverage.lines}` e `${coverage.branches}`, com os mesmos valores por defeito; o `harness check` passa os valores do `.harness.yaml` com `-D`. Assim há uma só fonte de verdade e `./mvnw verify` continua a funcionar sem a harness.

## Justificação

A cobertura de ramos apanha caminhos não testados que a de linhas não vê. Os limiares são configuração do projeto, não do código da harness.

## Consequências

Cumprir o limiar de ramos exige mais testes, também ao agente. A cobertura não mede a qualidade das verificações; isso é tratado pelos testes de mutação.
