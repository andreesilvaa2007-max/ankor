# ADR-0036: Definir os limiares de cobertura ao criar o projeto

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 31b

## Contexto

Os limiares de cobertura ficam no `.harness.yaml` ([ADR-0035](0035-cobertura-de-testes.md)). É preciso decidir como são definidos ao criar o projeto.

## Opções consideradas

- só os valores por defeito do pack, editando depois
- opções no `harness new`
- **opções no `harness new` + pergunta no modo interativo**
- só valores por defeito + o `harness doctor` mostra onde os mudar
- opções + `harness doctor`

## Decisão

Os valores por defeito vêm do `pack.yaml` (80% linhas, 70% ramos). O `harness new` aceita `--coverage-lines N` e `--coverage-branches N`; no modo interativo pergunta:

```
Cobertura mínima de linhas (%) [80]:
Cobertura mínima de ramos (%) [70]:
```

Carregar Enter aceita o valor por defeito. O resultado é gravado no `.harness.yaml`. Com `--no-input`, usam-se as opções ou os valores do pack.

## Justificação

Quem cria o projeto fica a saber que os limiares existem e pode ajustá-los; quem não se importa aceita os valores standard com Enter.

## Consequências

O `harness new` fica com mais duas opções e duas perguntas.
