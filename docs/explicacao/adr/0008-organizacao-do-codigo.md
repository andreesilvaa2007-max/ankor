# ADR-0008: Organização do código

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 7

## Contexto

É preciso decidir: organização do código.

## Opções consideradas

- ficheiro único
- ficheiro por comando
- camadas com packs em Python
- plugins (*entry points*)
- **camadas + packs como configuração**

## Decisão

`cli` → `commands` → `services` (+ `models`); os packs de linguagem são pastas com configuração + templates, descobertas automaticamente.

## Justificação

Cada ficheiro tem uma responsabilidade; os serviços isolam as ferramentas externas, o que facilita os testes com *mocks*. Adicionar uma linguagem não exige programar nem mexer no núcleo, o que é um sistema de plugins simples, baseado em pastas.

## Consequências

O que não couber em configuração fica limitado. Uma pasta de packs do utilizador fica por decidir (55).
