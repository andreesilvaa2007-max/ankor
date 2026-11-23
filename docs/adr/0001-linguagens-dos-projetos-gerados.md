# ADR-0001: Linguagens dos projetos gerados

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 1a

## Contexto

a harness tem de gerar projetos; o enunciado deixa a stack em aberto.

## Opções consideradas

- só Java
- Java + Python completos
- Java + JS/TS
- só Python
- **Java principal + estrutura modular com 2.º exemplo mínimo**

## Decisão

Java (Maven) como pack principal; arquitetura por packs; 2.º exemplo mínimo em Python; guia "como adicionar uma linguagem".

## Justificação

Java cobre todos os temas práticos da cadeira (Maven, JUnit, JaCoCo, NullAway/LiquidJava). O 2.º pack prova a reutilização sem duplicar o trabalho a 12 dias do prazo.

## Consequências

O pack Python fica propositadamente incompleto, o que tem de ser declarado nas limitações.
