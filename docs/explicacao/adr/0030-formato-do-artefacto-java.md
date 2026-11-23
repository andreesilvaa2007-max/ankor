# ADR-0030: Formato do artefacto Java

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 28

## Contexto

Um `.jar` normal só contém as classes do próprio projeto. Se o projeto usar bibliotecas, `java -jar` falha por não encontrar as classes delas. O artefacto é o que a entrega contínua publica na GitHub Release.

## Opções consideradas

- `.jar` simples
- `.jar` com `Main-Class` no manifest
- fat jar (todas as dependências num só `.jar`, via `maven-shade-plugin`)
- **`.jar` + pasta `lib/` com as dependências, num ZIP**
- imagem Docker publicada no GHCR

## Decisão

A build produz:

```
notas-1.0.0.zip
└── notas-1.0.0/
    ├── notas.jar      # só o nosso código; manifest com Main-Class e Class-Path: lib/…
    └── lib/           # dependências, cada uma no seu .jar intacto
```

Uso: descompactar e `java -jar notas.jar <argumentos>`. O ZIP é o artefacto publicado na Release.

## Justificação

Separação clara entre o código do projeto e o de terceiros; nunca há conflitos entre ficheiros de dependências diferentes; os avisos de licença de cada biblioteca ficam dentro do seu próprio `.jar`, como as licenças permissivas exigem. É a forma como o próprio Maven é distribuído.

## Consequências

Quem descarrega tem de descompactar e manter a estrutura de pastas. A publicação de uma imagem Docker é tratada na decisão sobre o release dos projetos gerados.
