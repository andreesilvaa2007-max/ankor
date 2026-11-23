# ADR-0025: Versionamento

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 22

## Contexto

É preciso decidir: versionamento.

## Opções consideradas

- SemVer
- CalVer
- número simples
- SemVer automático
- **SemVer + versão da harness em cada projeto**

## Decisão

SemVer (`vMAIOR.MENOR.PATCH`; `v0.x` significa em desenvolvimento) + `harness_version` no `.harness.yaml`; o `harness doctor` avisa se a harness instalada for diferente.

## Justificação

O número comunica o risco de atualizar; liga-se aos Conventional Commits (`fix` → PATCH, `feat` → MENOR, `feat!` → MAIOR). Fica registado que versão do arnês criou cada projeto.

## Consequências

—
