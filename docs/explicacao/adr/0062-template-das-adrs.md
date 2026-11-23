# ADR-0062: Template das ADRs

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 60b

## Contexto

As ADRs seguiam um formato próprio próximo do de Nygard (contexto, opções, decisão, justificação, consequências). O formato MADR, mantido pela organização adr.github.io, acrescenta fatores de decisão, prós e contras de cada opção, decisores e forma de confirmação.

## Opções consideradas

- manter o formato atual
- formato de Nygard
- MADR completo
- MADR curto
- **MADR completo, também nos projetos gerados**

## Decisão

- As ADRs deste repositório usam o template MADR completo, com as secções em português e front matter com estado, data e decisores.
- As ADRs existentes são convertidas para este formato.
- Os projetos gerados incluem `docs/adr/` com o template MADR e uma primeira ADR a registar a adoção de ADRs.

## Justificação

O MADR é amplamente usado e regista explicitamente as vantagens e desvantagens de cada opção, não apenas a escolhida. Os projetos gerados passam a registar decisões desde o início.

## Consequências

As ADRs ficam mais longas. A conversão das ADRs existentes exige trabalho.
