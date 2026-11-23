# ADR-0002: Tipo de aplicação Java gerada

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 1b

## Contexto

o projeto gerado precisa de código de exemplo para haver o que compilar, testar e analisar.

## Opções consideradas

- **programa de terminal**
- API Spring Boot
- API Javalin
- biblioteca
- vários templates

## Decisão

Programa de terminal simples; template web com Javalin como extensão opcional.

## Justificação

O que é avaliado é a harness, não a aplicação. O exemplo deve ser pequeno e fácil de explicar, e o tipo de programa já é conhecido dos guiões.

## Consequências

O CD é **entrega contínua** (publicar o `.jar`), não deployment contínuo. O enunciado diz "quando aplicável", e para um programa de terminal não há onde fazer deployment.
