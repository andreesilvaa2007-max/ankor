# ADR-0016: Passos do `harness new`

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 14

## Contexto

É preciso decidir: passos do `harness new`.

## Opções consideradas

- só ficheiros
- + git
- + hooks + docker
- + GitHub
- **+ check final**

## Decisão

Ficheiros → `git init` + commit inicial (com a versão da harness) → `pre-commit install` → `docker build` → `--github` opcional (`gh repo create`, push, proteção da `main`) → `harness check`. Cada passo é desligável (`--no-git`, `--no-docker`, `--skip-check`). Se um passo opcional falhar, avisa e não apaga o projeto.

## Justificação

O projeto não está vazio (tem exemplo e testes). Verifica que o template não está partido e que o ambiente do utilizador funciona; estabelece uma **linha de base verde** (sem ela, o agente não consegue saber se um erro é seu); aquece a cache do Maven.

## Consequências

A primeira vez é lenta. A proteção de branches em repos privados pode exigir um plano pago (confirmar o Student Pack).
