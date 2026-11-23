---
status: proposta
date: 2026-11-23
---

# ADR-0025: Versionamento

## Contexto e problema

As versões são tags na `main`; é preciso definir o significado dos números.

## Fatores de decisão

* comunicar o risco de atualizar
* rastrear que versão gerou cada projeto

## Opções consideradas

* SemVer
* CalVer
* Número simples
* SemVer automático
* SemVer + versão da harness em cada projeto

## Resultado da decisão

Opção escolhida: «SemVer + versão da harness em cada projeto», porque o número comunica risco e fica registado que versão gerou cada projeto.

SemVer (`vMAIOR.MENOR.PATCH`; `v0.x` significa em desenvolvimento) + `harness_version` no `.harness.yaml`; o `harness doctor` avisa se a harness instalada for diferente.

**Justificação.** O número comunica o risco de atualizar; liga-se aos Conventional Commits (`fix` → PATCH, `feat` → MENOR, `feat!` → MAIOR). Fica registado que versão do arnês criou cada projeto.

### Consequências

* Bom, porque `fix` → PATCH, `feat` → MENOR, `feat!` → MAIOR

### Confirmação

`harness doctor` compara versões.

## Prós e contras das opções

### SemVer

* Bom, porque padrão; número comunica o tipo de mudança
* Mau, porque exige disciplina

### CalVer

* Bom, porque diz quando saiu
* Mau, porque não diz se é compatível

### Número simples

* Bom, porque simples
* Mau, porque não comunica nada

### SemVer automático

* Bom, porque sem erros humanos
* Mau, porque mais uma ferramenta

### SemVer + versão da harness em cada projeto (escolhida)

* Bom, porque rastreia o arnês que criou cada projeto; aviso no `doctor`

## Mais informação

* Decisão n.º 22 do plano de decisões ([roadmap](../../roadmap.md)).
