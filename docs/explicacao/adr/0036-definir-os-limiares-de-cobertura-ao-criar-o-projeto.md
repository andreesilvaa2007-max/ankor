---
status: proposta
date: 2026-11-24
---

# ADR-0036: Definir os limiares de cobertura ao criar o projeto

## Contexto e problema

Os limiares vivem no `.harness.yaml`; falta decidir como são escolhidos na criação.

## Fatores de decisão

* visibilidade dos limiares
* valores por defeito simples

## Opções consideradas

* Só valores do pack
* Opções no `harness new`
* Opções + pergunta interativa
* Valores do pack + `doctor` mostra onde mudar
* Opções + `doctor`

## Resultado da decisão

Opção escolhida: «Opções + pergunta interativa», porque torna os limiares visíveis sem obrigar a escolher.

Os valores por defeito vêm do `pack.yaml` (80% linhas, 70% ramos). O `harness new` aceita `--coverage-lines N` e `--coverage-branches N`; no modo interativo pergunta:

```
Cobertura mínima de linhas (%) [80]:
Cobertura mínima de ramos (%) [70]:
```

Carregar Enter aceita o valor por defeito. O resultado é gravado no `.harness.yaml`. Com `--no-input`, usam-se as opções ou os valores do pack.

**Justificação.** Quem cria o projeto fica a saber que os limiares existem e pode ajustá-los; quem não se importa aceita os valores standard com Enter.

### Consequências


O `harness new` fica com mais duas opções e duas perguntas.

### Confirmação

Teste com `--coverage-lines` e com `--no-input`.

## Prós e contras das opções

### Só valores do pack

* Bom, porque simples
* Mau, porque pouco visível

### Opções no `harness new`

* Bom, porque escolha à nascença
* Mau, porque mais opções

### Opções + pergunta interativa (escolhida)

* Bom, porque quem cria fica a saber; Enter aceita o padrão
* Mau, porque mais duas perguntas

### Valores do pack + `doctor` mostra onde mudar

* Bom, porque `new` simples
* Mau, porque depende de correr o `doctor`

### Opções + `doctor`

* Bom, porque flexível
* Mau, porque mais opções

## Mais informação

* Decisão n.º 31b do plano de decisões ([roadmap](../../roadmap.md)).
