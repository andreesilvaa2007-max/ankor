---
status: proposta
date: 2026-11-24
---

# ADR-0030: Formato do artefacto Java

## Contexto e problema

Um `.jar` normal não inclui dependências; o artefacto é publicado na release.

## Fatores de decisão

* correr depois de descarregar
* avisos de licença de terceiros
* sem conflitos

## Opções consideradas

* `.jar` simples
* `.jar` + `Main-Class`
* Fat jar
* `.jar` + `lib/` num ZIP
* Imagem Docker no GHCR

## Resultado da decisão

Opção escolhida: «`.jar` + `lib/` num ZIP», porque separa código próprio e de terceiros e mantém os avisos de licença de cada dependência.

A build produz:

```
notas-1.0.0.zip
└── notas-1.0.0/
    ├── notas.jar      # só o nosso código; manifest com Main-Class e Class-Path: lib/…
    └── lib/           # dependências, cada uma no seu .jar intacto
```

Uso: descompactar e `java -jar notas.jar <argumentos>`. O ZIP é o artefacto publicado na Release.

**Justificação.** Separação clara entre o código do projeto e o de terceiros; nunca há conflitos entre ficheiros de dependências diferentes; os avisos de licença de cada biblioteca ficam dentro do seu próprio `.jar`, como as licenças permissivas exigem. É a forma como o próprio Maven é distribuído.

### Consequências

* Bom, porque sem conflitos entre dependências
* Mau, porque um passo a mais para o utilizador

Quem descarrega tem de descompactar e manter a estrutura de pastas. A publicação de uma imagem Docker é tratada na decisão sobre o release dos projetos gerados.

### Confirmação

Release contém `notas-X.Y.Z.zip` que corre após descompactar.

## Prós e contras das opções

### `.jar` simples

* Bom, porque pequeno
* Mau, porque não corre com dependências

### `.jar` + `Main-Class`

* Bom, porque `java -jar` funciona
* Mau, porque falha com dependências

### Fat jar

* Bom, porque um ficheiro que corre sempre
* Mau, porque conflitos possíveis; avisos de licença a juntar

### `.jar` + `lib/` num ZIP (escolhida)

* Bom, porque separação clara; licenças intactas; como o Maven é distribuído
* Mau, porque descompactar antes de correr

### Imagem Docker no GHCR

* Bom, porque sem Java
* Mau, porque imagem grande para um programa pequeno

## Mais informação

* Decisão n.º 28 do plano de decisões ([roadmap](../../roadmap.md)).
