---
status: proposta
date: 2026-11-24
---

# ADR-0039: Ferramentas de análise estática Java

## Contexto e problema

Há várias famílias de análise estática (formatação, estilo, bugs, propriedades), com custos diferentes.

## Fatores de decisão

* cada projeto escolhe o rigor
* cobrir as ferramentas do Guião 7

## Opções consideradas

* Mínimo: Spotless + NullAway
* + Checkstyle
* + Checker Framework
* + LiquidJava
* + SpotBugs
* Todas disponíveis, escolhidas na criação

## Resultado da decisão

Opção escolhida: «Todas disponíveis, escolhidas na criação», porque cada projeto escolhe o rigor adequado.

O pack Java disponibiliza Spotless, Error Prone + NullAway, Checkstyle, Checker Framework, LiquidJava e SpotBugs. Quem cria o projeto escolhe quais usar; a escolha é gravada no `.harness.yaml` (`analysis: [...]`) e o `pom.xml.j2` inclui apenas os plugins escolhidos. O `pack.yaml` declara as ferramentas disponíveis. Os valores por defeito e o tratamento de ferramentas sobrepostas são decididos em ADRs próprias.

**Justificação.** Cada projeto escolhe o nível de rigor adequado. Demonstra que o pack é configurável e cobre as ferramentas estudadas.

### Consequências

* Bom, porque `pom.xml.j2` inclui só o escolhido
* Mau, porque compatibilidade do LiquidJava com Java 21 a confirmar

- O número de combinações torna impossível testar todas; o teste ponta a ponta cobre apenas algumas.
- Spotless e Checkstyle podem ter regras contraditórias; NullAway e Checker Framework sobrepõem-se na verificação de nulos.
- A compatibilidade do LiquidJava com Java 21 tem de ser confirmada.

### Confirmação

Teste dos três perfis na CI semanal.

## Prós e contras das opções

### Mínimo: Spotless + NullAway

* Bom, porque rápido, apanha nulos
* Mau, porque sem estilo nem verificação profunda

### + Checkstyle

* Bom, porque convenções
* Mau, porque conflito com Spotless

### + Checker Framework

* Bom, porque verificação rigorosa
* Mau, porque lento, muitas anotações

### + LiquidJava

* Bom, porque investigação da FCUL
* Mau, porque ferramenta menos madura

### + SpotBugs

* Bom, porque bugs no bytecode
* Mau, porque mais lento

### Todas disponíveis, escolhidas na criação (escolhida)

* Bom, porque flexível, cobre tudo
* Mau, porque muitas combinações, conflitos a resolver

## Mais informação

* Decisão n.º 34 do plano de decisões ([roadmap](../../roadmap.md)).
