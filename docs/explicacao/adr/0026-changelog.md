---
status: proposta
date: 2026-11-24
---

# ADR-0026: Changelog

## Contexto e problema

O `git log` serve quem desenvolve; quem usa precisa de um resumo por versão.

## Fatores de decisão

* não ser esquecido
* ficar no repositório (ZIP de entrega)

## Opções consideradas

* Nenhum
* Manual (Keep a Changelog)
* Gerado com git-cliff
* Notas automáticas da GitHub Release
* Gerado + `CHANGELOG.md` + Release

## Resultado da decisão

Opção escolhida: «Gerado + `CHANGELOG.md` + Release», porque aproveita os Conventional Commits e fica no repositório e na Release.

Ao criar uma versão, o `git-cliff` gera a secção dessa versão a partir dos commits desde a tag anterior (`feat` → Adicionado, `fix` → Corrigido, …), escreve-a no `CHANGELOG.md` e o mesmo texto é usado na GitHub Release. Aplica-se à harness e aos projetos gerados.

**Justificação.** Aproveita os Conventional Commits ([ADR-0024](0024-mensagens-de-commit.md)), por isso nunca fica esquecido. Há uma só fonte para as duas saídas, e o changelog fica no repositório (e no ZIP de entrega), não só no GitHub.

### Consequências

* Mau, porque qualidade depende das mensagens de commit

Mais uma ferramenta e um passo no workflow de release. A qualidade do changelog depende da qualidade das mensagens de commit.

### Confirmação

Workflow de release gera e publica o changelog.

## Prós e contras das opções

### Nenhum

* Bom, porque zero trabalho
* Mau, porque sem resumo para utilizadores

### Manual (Keep a Changelog)

* Bom, porque mais legível
* Mau, porque esquece-se facilmente

### Gerado com git-cliff

* Bom, porque nunca esquecido
* Mau, porque mais uma ferramenta

### Notas automáticas da GitHub Release

* Bom, porque nativo
* Mau, porque fica só no GitHub

### Gerado + `CHANGELOG.md` + Release (escolhida)

* Bom, porque uma fonte, dois destinos
* Mau, porque passo extra no release

## Mais informação

* Decisão n.º 23 do plano de decisões ([roadmap](../../roadmap.md)).
