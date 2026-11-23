# ADR-0006: Instalação e gestão de dependências

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 5

## Contexto

É preciso decidir: instalação e gestão de dependências.

## Opções consideradas

- venv + pip à mão
- pipx
- **uv**
- `install.sh` (`curl | bash`)
- imagem Docker

## Decisão

Uv — `uv tool install` para os utilizadores; `uv sync`, `uv run` e `uv.lock` para o desenvolvimento.

## Justificação

Uma ferramenta para tudo (versões de Python, venv, dependências, lockfile, instalação), muito rápida. O `uv.lock` dá reprodutibilidade. O `curl | bash` é má prática de segurança, e a harness dentro de Docker obrigaria a Docker-dentro-de-Docker.

## Consequências

É preciso instalar o uv. O `.venv/` não vai para o Git (só a receita: `pyproject.toml` + `uv.lock`).
