---
status: proposta
date: 2026-11-23
---

# ADR-0008: Organização do código

## Contexto e problema

O código da harness tem comandos, integrações com ferramentas externas e conhecimento específico de cada linguagem.

## Fatores de decisão

* responsabilidades claras
* testabilidade com mocks
* acrescentar linguagens sem mexer no núcleo

## Opções consideradas

* Ficheiro único
* Um ficheiro por comando
* Camadas com packs em Python
* Plugins (entry points)
* Camadas + packs descritos por configuração

## Resultado da decisão

Opção escolhida: «Camadas + packs descritos por configuração», porque cada camada tem uma responsabilidade e os packs funcionam como plugins baseados em pastas.

`cli` → `commands` → `services` (+ `models`); os packs de linguagem são pastas com configuração + templates, descobertas automaticamente.

**Justificação.** Cada ficheiro tem uma responsabilidade; os serviços isolam as ferramentas externas, o que facilita os testes com *mocks*. Adicionar uma linguagem não exige programar nem mexer no núcleo, o que é um sistema de plugins simples, baseado em pastas.

### Consequências

* Bom, porque comandos testáveis sem Docker real
* Mau, porque requer validação rigorosa da configuração dos packs

O que não couber em configuração fica limitado. Uma pasta de packs do utilizador fica por decidir (55).

### Confirmação

Testes unitários usam mocks dos `services`; o pack Python não exige alterações ao núcleo.

## Prós e contras das opções

### Ficheiro único

* Bom, porque tudo à vista
* Mau, porque torna-se impossível de navegar

### Um ficheiro por comando

* Bom, porque fácil de encontrar cada comando
* Mau, porque código partilhado disperso

### Camadas com packs em Python

* Bom, porque camadas testáveis
* Mau, porque acrescentar linguagem exige programar

### Plugins (entry points)

* Bom, porque muito extensível
* Mau, porque mecanismos avançados, exagerados para o tamanho

### Camadas + packs descritos por configuração (escolhida)

* Bom, porque `services/` isola cada ferramenta externa
* Bom, porque nova linguagem = pasta com `pack.yaml` + templates
* Mau, porque o que não cabe em configuração fica limitado

## Mais informação

* Decisão n.º 7 do plano de decisões ([roadmap](../../roadmap.md)).
