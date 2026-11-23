---
status: proposta
date: 2026-11-23
---

# ADR-0006: Instalação e gestão de dependências

## Contexto e problema

A harness é uma ferramenta Python e precisa de ser instalada sem conflitos com outros pacotes; o desenvolvimento precisa de versões reprodutíveis.

## Fatores de decisão

* instalação isolada
* reprodutibilidade (lockfile)
* uma ferramenta para tudo

## Opções consideradas

* venv + pip à mão
* pipx
* uv
* `install.sh` (`curl | bash`)
* Imagem Docker da harness

## Resultado da decisão

Opção escolhida: «uv», porque resolve instalação e desenvolvimento com a mesma ferramenta e dá reprodutibilidade através do `uv.lock`.

Uv — `uv tool install` para os utilizadores; `uv sync`, `uv run` e `uv.lock` para o desenvolvimento.

**Justificação.** Uma ferramenta para tudo (versões de Python, venv, dependências, lockfile, instalação), muito rápida. O `uv.lock` dá reprodutibilidade. O `curl | bash` é má prática de segurança, e a harness dentro de Docker obrigaria a Docker-dentro-de-Docker.

### Consequências

* Bom, porque `pyproject.toml` + `uv.lock` versionados; `.venv/` fora do Git
* Mau, porque exige instalar o uv

É preciso instalar o uv. O `.venv/` não vai para o Git (só a receita: `pyproject.toml` + `uv.lock`).

### Confirmação

A CI instala com `uv sync` a partir do lock.

## Prós e contras das opções

### venv + pip à mão

* Bom, porque método base
* Mau, porque comando só disponível com o venv ativo

### pipx

* Bom, porque padrão para ferramentas Python, isolado
* Mau, porque não resolve dependências de desenvolvimento nem lockfile

### uv (escolhida)

* Bom, porque instala ferramentas, gere Python, venv, dependências e `uv.lock`
* Bom, porque muito rápido
* Mau, porque mais uma ferramenta a instalar
* Mau, porque mais recente

### `install.sh` (`curl | bash`)

* Bom, porque um comando para o utilizador
* Mau, porque executar código remoto sem o ler é má prática de segurança

### Imagem Docker da harness

* Bom, porque sem Python no sistema
* Mau, porque a harness lança contentores: Docker dentro de Docker

## Mais informação

* Decisão n.º 5 do plano de decisões ([roadmap](../../roadmap.md)).
