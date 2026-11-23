# ADR-0020: Docker Compose

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 17

## Contexto

É preciso decidir: docker compose.

## Opções consideradas

- só Dockerfile + `docker run` no código
- Compose por projeto
- Compose só no template web
- **Compose por projeto + base de dados no template web**

## Decisão

Cada projeto tem `compose.yaml` (serviço `app` construído a partir do `Dockerfile`, pasta montada, volume da cache Maven, limites). A harness usa `docker compose run --rm app …`, e o devcontainer usa o compose.

## Justificação

A configuração de execução fica declarada no projeto em vez de escondida no código da harness; qualquer pessoa corre os testes sem a harness. É coerente com "a configuração vive no projeto".

## Consequências

—
