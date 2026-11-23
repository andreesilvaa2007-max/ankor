# ADR-0049: Release e distribuição da harness

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 41

## Contexto

A harness distribui-se como pacote Python: `uv build` produz um wheel (pronto a instalar) e um sdist (código-fonte). Enquanto o repositório for privado, só o grupo consegue instalar a partir do GitHub; a avaliação é feita a partir do ZIP do repositório.

## Opções consideradas

- só tags, instalando diretamente do Git
- wheel e sdist anexados à GitHub Release
- publicação no PyPI
- **wheel e sdist na Release, versão obtida da tag, checksums e atestação**
- o anterior + PyPI depois de o repositório ser público

## Decisão

- Uma tag `vX.Y.Z` gera wheel e sdist com `uv build` e publica-os na GitHub Release com um `SHA256SUMS`.
- A versão do pacote é dinâmica, obtida da tag Git.
- A atestação de proveniência corre apenas quando o repositório é público.
- É o mesmo processo dos projetos gerados ([ADR-0048](0048-release-dos-projetos-gerados.md)).
- Instalação a partir do ZIP de entrega: `uv tool install .` na pasta descompactada (documentado no README).
- A publicação no PyPI será reavaliada depois da avaliação.

## Justificação

Um só processo de release para a harness e para os projetos, com a tag como única fonte da versão. O PyPI é público e as versões publicadas não podem ser apagadas, o que é incompatível com o repositório privado durante o semestre.

## Consequências

A build Python precisa de configuração para a versão dinâmica. Até a decisão sobre o PyPI ser tomada, a instalação por URL é mais longa do que `uv tool install <nome>`.
