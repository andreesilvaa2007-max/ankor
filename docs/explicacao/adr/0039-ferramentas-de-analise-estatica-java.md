# ADR-0039: Ferramentas de análise estática Java

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 34

## Contexto

Há várias famílias de análise estática para Java: formatação (Spotless), estilo (Checkstyle), padrões de bugs (Error Prone, SpotBugs) e verificação de propriedades (NullAway, Checker Framework, LiquidJava). Cada uma deteta problemas diferentes, com custos diferentes em tempo de build e em anotações no código.

## Opções consideradas

- mínimo: Spotless + Error Prone com NullAway
- o mínimo + Checkstyle
- o mínimo + Checker Framework
- o mínimo + LiquidJava
- o mínimo + SpotBugs
- **todas disponíveis, escolhidas na criação do projeto**

## Decisão

O pack Java disponibiliza Spotless, Error Prone + NullAway, Checkstyle, Checker Framework, LiquidJava e SpotBugs. Quem cria o projeto escolhe quais usar; a escolha é gravada no `.harness.yaml` (`analysis: [...]`) e o `pom.xml.j2` inclui apenas os plugins escolhidos. O `pack.yaml` declara as ferramentas disponíveis. Os valores por defeito e o tratamento de ferramentas sobrepostas são decididos em ADRs próprias.

## Justificação

Cada projeto escolhe o nível de rigor adequado. Demonstra que o pack é configurável e cobre as ferramentas estudadas.

## Consequências

- O número de combinações torna impossível testar todas; o teste ponta a ponta cobre apenas algumas.
- Spotless e Checkstyle podem ter regras contraditórias; NullAway e Checker Framework sobrepõem-se na verificação de nulos.
- A compatibilidade do LiquidJava com Java 21 tem de ser confirmada.
