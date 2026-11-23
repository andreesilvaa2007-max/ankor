---
status: proposta
date: 2026-11-24
---

# ADR-0049: Release e distribuição da harness

## Contexto e problema

A harness distribui-se como pacote Python (wheel e sdist); o repositório é privado até à avaliação.

## Fatores de decisão

* mesmo processo dos projetos
* compatível com repositório privado

## Opções consideradas

* Só tags + instalar do Git
* Wheel + sdist na Release
* PyPI
* Wheel + sdist + versão da tag + checksums + atestação
* O anterior + PyPI depois de público

## Resultado da decisão

Opção escolhida: «Wheel + sdist + versão da tag + checksums + atestação», porque um só processo de release e compatível com o repositório privado; PyPI reavaliado após a avaliação.

- Uma tag `vX.Y.Z` gera wheel e sdist com `uv build` e publica-os na GitHub Release com um `SHA256SUMS`.
- A versão do pacote é dinâmica, obtida da tag Git.
- A atestação de proveniência corre apenas quando o repositório é público.
- É o mesmo processo dos projetos gerados ([ADR-0048](0048-release-dos-projetos-gerados.md)).
- Instalação a partir do ZIP de entrega: `uv tool install .` na pasta descompactada (documentado no README).
- A publicação no PyPI será reavaliada depois da avaliação.

**Justificação.** Um só processo de release para a harness e para os projetos, com a tag como única fonte da versão. O PyPI é público e as versões publicadas não podem ser apagadas, o que é incompatível com o repositório privado durante o semestre.

### Consequências

* Bom, porque avaliação instala a partir do ZIP com `uv tool install .`
* Mau, porque URL de instalação longo

A build Python precisa de configuração para a versão dinâmica. Até a decisão sobre o PyPI ser tomada, a instalação por URL é mais longa do que `uv tool install <nome>`.

### Confirmação

Release contém wheel, sdist e `SHA256SUMS`.

## Prós e contras das opções

### Só tags + instalar do Git

* Bom, porque nada a publicar
* Mau, porque constrói em cada máquina; exige acesso

### Wheel + sdist na Release

* Bom, porque pacote testado pela CI
* Mau, porque URL comprido

### PyPI

* Bom, porque instalação curta
* Mau, porque público e irreversível; nome possivelmente ocupado

### Wheel + sdist + versão da tag + checksums + atestação (escolhida)

* Bom, porque processo igual ao dos projetos
* Mau, porque configuração de versão dinâmica

### O anterior + PyPI depois de público

* Bom, porque instalação curta depois
* Mau, porque só compensa se o projeto for mantido

## Mais informação

* Decisão n.º 41 do plano de decisões ([roadmap](../../roadmap.md)).
