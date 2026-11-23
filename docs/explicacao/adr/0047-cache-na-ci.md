# ADR-0047: Cache na CI

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 39

## Contexto

Cada execução do GitHub Actions começa numa máquina vazia. Sem cache, todas as execuções descarregam as dependências Python, constroem a imagem Docker de raiz e descarregam as dependências Maven, o que torna a CI lenta e consome minutos.

## Opções consideradas

- sem cache
- cache do uv
- cache do uv e do Maven
- **cache do uv, do Maven e das camadas Docker**
- o anterior + imagem base pré-construída publicada no GHCR

## Decisão

- **uv:** `setup-uv` com `enable-cache`, chave derivada do `uv.lock`.
- **Maven:** cache de `~/.m2` com chave derivada do hash do `pom.xml`. Como o Maven corre no contentor, o `compose.yaml` aceita uma variável de ambiente que faz o volume da cache Maven apontar para a pasta guardada pela CI.
- **Docker:** `docker buildx` com `cache-from` e `cache-to` do tipo `gha`.

## Justificação

As etapas mais pesadas deixam de se repetir quando nada mudou. As chaves baseadas em hashes garantem que a cache é invalidada quando as dependências mudam.

## Consequências

Mais configuração nos workflows e no `compose.yaml`. A cache do GitHub tem um limite de 10 GB por repositório.
