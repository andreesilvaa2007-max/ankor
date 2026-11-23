---
status: proposta
date: 2026-11-24
---

# ADR-0035: Cobertura de testes

## Contexto e problema

A cobertura mostra o que não é testado; a de ramos é mais exigente do que a de linhas. Não prova a qualidade dos testes.

## Fatores de decisão

* detetar caminhos não testados
* configuração por projeto, fonte única

## Opções consideradas

* Só relatório
* Linhas 80%
* Linhas 80% + ramos 70%
* O anterior, configurável no `.harness.yaml`
* Não descer em relação à `main`

## Resultado da decisão

Opção escolhida: «O anterior, configurável no `.harness.yaml`», porque apanha ramos não testados e mantém a configuração no projeto.

- JaCoCo; o `harness check` falha se a cobertura de linhas for inferior a 80% ou a de ramos inferior a 70%.
- Os limiares ficam no `.harness.yaml` (`coverage.lines`, `coverage.branches`).
- O `pom.xml` usa as propriedades `${coverage.lines}` e `${coverage.branches}`, com os mesmos valores por defeito; o `harness check` passa os valores do `.harness.yaml` com `-D`. Assim há uma só fonte de verdade e `./mvnw verify` continua a funcionar sem a harness.

**Justificação.** A cobertura de ramos apanha caminhos não testados que a de linhas não vê. Os limiares são configuração do projeto, não do código da harness.

### Consequências

* Bom, porque `pom.xml` usa `${coverage.*}`; `harness check` passa os valores
* Mau, porque cobertura não mede a qualidade das verificações

Cumprir o limiar de ramos exige mais testes, também ao agente. A cobertura não mede a qualidade das verificações; isso é tratado pelos testes de mutação.

### Confirmação

`harness check` falha abaixo dos limiares.

## Prós e contras das opções

### Só relatório

* Bom, porque visibilidade
* Mau, porque não bloqueia

### Linhas 80%

* Bom, porque valor comum
* Mau, porque ignora ramos

### Linhas 80% + ramos 70%

* Bom, porque mais rigoroso
* Mau, porque mais testes necessários

### O anterior, configurável no `.harness.yaml` (escolhida)

* Bom, porque fonte única, por projeto

### Não descer em relação à `main`

* Bom, porque bom para projetos antigos
* Mau, porque guardar e comparar valores

## Mais informação

* Decisão n.º 31 do plano de decisões ([roadmap](../../roadmap.md)).
