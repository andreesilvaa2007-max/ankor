# ADR-0026: Changelog

- **Estado:** Proposta
- **Data:** 2026-11-24
- **Decisão do plano:** 23

## Contexto

O `git log` tem todos os commits e está escrito para quem desenvolve. Quem usa a harness (ou um projeto gerado) precisa de um resumo, por versão, do que mudou.

## Opções consideradas

- nenhum (`git log` + tags)
- `CHANGELOG.md` escrito à mão (formato Keep a Changelog)
- gerado a partir dos Conventional Commits (`git-cliff`)
- notas automáticas da GitHub Release (títulos dos PRs)
- **gerado a partir dos commits, gravado no `CHANGELOG.md` e usado como texto da GitHub Release**

## Decisão

Ao criar uma versão, o `git-cliff` gera a secção dessa versão a partir dos commits desde a tag anterior (`feat` → Adicionado, `fix` → Corrigido, …), escreve-a no `CHANGELOG.md` e o mesmo texto é usado na GitHub Release. Aplica-se à harness e aos projetos gerados.

## Justificação

Aproveita os Conventional Commits ([ADR-0024](0024-mensagens-de-commit.md)), por isso nunca fica esquecido. Há uma só fonte para as duas saídas, e o changelog fica no repositório (e no ZIP de entrega), não só no GitHub.

## Consequências

Mais uma ferramenta e um passo no workflow de release. A qualidade do changelog depende da qualidade das mensagens de commit.
