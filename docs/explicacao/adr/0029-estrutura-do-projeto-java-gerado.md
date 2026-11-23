---
status: proposta
date: 2026-11-24
---

# ADR-0029: Estrutura do projeto Java gerado

## Contexto e problema

O exemplo gerado tem de ter conteúdo real para o `check` final; em Java, a pasta tem de corresponder ao pacote.

## Fatores de decisão

* desenho testável
* pacote certo desde o início
* sem código de exemplo inútil

## Opções consideradas

* Só `Main` + teste
* Lógica separada do `main`
* + `--package`
* + `--describe` substitui o exemplo
* + `harness run`

## Resultado da decisão

Opção escolhida: «+ `--describe` substitui o exemplo», porque mostra o desenho testável e o projeto nasce com o pacote certo.

```
src/main/java/<pacote>/
├── Main.java          # só lê argumentos e imprime
└── Calculadora.java   # a lógica (ex.: média), testável
src/test/java/<pacote>/
└── CalculadoraTest.java
```

- `harness new … --package <pacote>`; se faltar, pergunta, com valor por defeito derivado do nome do projeto. O `groupId`/`artifactId` do `pom.xml` seguem o pacote e o nome.
- Com `--describe`, o pedido ao agente inclui criar o código do domínio pedido e apagar o exemplo.

**Justificação.** Separar a entrada/saída da lógica é o desenho testável recomendado: há casos reais para testar e para a análise estática. O pacote correto desde o início evita renomeações. O código de exemplo não fica no projeto quando o agente cria o domínio.

### Consequências


O pedido gerado pelo `harness task` para o `--describe` tem de incluir a instrução de apagar o exemplo. Um comando `harness run` é tratado noutra decisão (comandos extra).

### Confirmação

Teste ponta a ponta com `--package`.

## Prós e contras das opções

### Só `Main` + teste

* Bom, porque mínimo
* Mau, porque pouco para testar e analisar

### Lógica separada do `main`

* Bom, porque desenho testável
* Mau, porque ficheiros de exemplo a apagar

### + `--package`

* Bom, porque pacote correto à nascença
* Mau, porque mais uma opção

### + `--describe` substitui o exemplo (escolhida)

* Bom, porque coerente com o papel do LLM; projeto sem lixo
* Mau, porque instrução extra no pedido ao agente

### + `harness run`

* Bom, porque correr sem saber Maven
* Mau, porque comando extra (decidido noutra ADR)

## Mais informação

* Decisão n.º 27 do plano de decisões ([roadmap](../../roadmap.md)).
