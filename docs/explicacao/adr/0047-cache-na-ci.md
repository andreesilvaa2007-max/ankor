---
status: proposta
date: 2026-11-24
---

# ADR-0047: Cache na CI

## Contexto e problema

Cada execução da CI começa numa máquina vazia.

## Fatores de decisão

* tempo
* minutos de CI

## Opções consideradas

* Sem cache
* Só uv
* uv + Maven
* uv + Maven + camadas Docker
* + imagem base no GHCR

## Resultado da decisão

Opção escolhida: «uv + Maven + camadas Docker», porque as etapas pesadas deixam de se repetir quando nada mudou.

- **uv:** `setup-uv` com `enable-cache`, chave derivada do `uv.lock`.
- **Maven:** cache de `~/.m2` com chave derivada do hash do `pom.xml`. Como o Maven corre no contentor, o `compose.yaml` aceita uma variável de ambiente que faz o volume da cache Maven apontar para a pasta guardada pela CI.
- **Docker:** `docker buildx` com `cache-from` e `cache-to` do tipo `gha`.

**Justificação.** As etapas mais pesadas deixam de se repetir quando nada mudou. As chaves baseadas em hashes garantem que a cache é invalidada quando as dependências mudam.

### Consequências

* Bom, porque chaves por hash invalidam a cache
* Mau, porque limite de 10 GB

Mais configuração nos workflows e no `compose.yaml`. A cache do GitHub tem um limite de 10 GB por repositório.

### Confirmação

Tempo da CI com cache comparado com sem cache.

## Prós e contras das opções

### Sem cache

* Bom, porque execuções limpas
* Mau, porque lento

### Só uv

* Bom, porque uma linha
* Mau, porque Docker e Maven sem cache

### uv + Maven

* Bom, porque maior ganho no e2e
* Mau, porque ajustar `compose.yaml`

### uv + Maven + camadas Docker (escolhida)

* Bom, porque tudo em cache
* Mau, porque mais configuração

### + imagem base no GHCR

* Bom, porque o mais rápido
* Mau, porque processo extra

## Mais informação

* Decisão n.º 39 do plano de decisões ([roadmap](../../roadmap.md)).
