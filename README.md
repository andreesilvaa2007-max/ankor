# Software Engineering Harness

> Cria projetos de software com as práticas de engenharia já montadas e põe agentes de IA a trabalhar dentro dessas regras.

A `harness` é uma ferramenta de linha de comandos que gera projetos com ambiente reproduzível em contentor, build, testes, análise estática, hooks, CI/CD e instruções para agentes — e que verifica, sempre da mesma forma, se um projeto está bom. Os agentes de desenvolvimento (Claude Code e outros) usam a harness para verificar o seu trabalho, e a harness consegue orquestrar uma tarefa completa de um agente até um pull request para revisão humana.

> **O LLM propõe, a harness verifica, o humano aprova.**

Projeto da unidade curricular de Práticas de Engenharia de Software (FCUL, 2026/2027).

> **Estado:** em planeamento. As decisões estão em [`docs/explicacao/adr/`](docs/explicacao/adr/README.md); a implementação ainda não começou ([roadmap](docs/roadmap.md)).

## Conteúdo

- [Contexto](#contexto)
- [Instalação](#instalação)
- [Utilização](#utilização)
- [Documentação](#documentação)
- [Contribuir](#contribuir)
- [Licença](#licença)

## Contexto

Uma *harness* é o arnês à volta de um projeto: tudo o que não é código de negócio, mas garante que o código é construído, testado e verificado sempre da mesma maneira — por uma pessoa, pela CI ou por um agente. O ponto central é um único comando, `harness check`, que decide se o projeto está bom e corre sempre dentro do mesmo contentor.

Um projeto gerado (pack Java) traz:

- ambiente em contentor (`Dockerfile`, `compose.yaml`, devcontainer);
- Maven com Maven Wrapper, JUnit 5, AssertJ e cobertura com JaCoCo;
- análise estática por perfis (Spotless, NullAway, Checkstyle, SpotBugs, Checker Framework, LiquidJava);
- hooks de Git, Conventional Commits, GitHub Flow e SemVer;
- CI e entrega contínua no GitHub Actions, com Dependabot;
- `AGENTS.md`, `CLAUDE.md` e configuração para agentes.

## Instalação

*A preencher com a primeira versão (`v0.1.0`).* Requisitos previstos: Git, Docker e [uv](https://docs.astral.sh/uv/).

```sh
uv tool install .        # a partir do repositório (por exemplo, do ZIP de entrega)
```

## Utilização

```sh
harness new notas --lang java                 # cria um projeto Java configurado
cd notas
harness check                                 # verifica o projeto no contentor
harness task "adiciona o cálculo da média"    # um agente faz a tarefa → check → PR
harness doctor                                # diagnostica o ambiente e o projeto
```

Todos os comandos: [`docs/referencia/comandos.md`](docs/referencia/comandos.md).

## Documentação

A documentação segue o [Diátaxis](https://diataxis.fr/) — índice em [`docs/README.md`](docs/README.md):

- **Tutorial:** [primeiro projeto](docs/tutorial/README.md)
- **Guias práticos:** [lista](docs/guias/README.md)
- **Referência:** [comandos](docs/referencia/comandos.md), [`.harness.yaml`](docs/referencia/harness-yaml.md), [ficheiros gerados](docs/referencia/projeto-gerado.md)
- **Explicação:** [arquitetura](docs/explicacao/arquitetura.md), [requisitos](docs/explicacao/requisitos.md), [limitações](docs/explicacao/limitacoes.md), [decisões (ADRs)](docs/explicacao/adr/README.md)

## Contribuir

- GitHub Flow: branches curtas (`feat/`, `fix/`, `docs/`, `ci/`…) a partir da `main`; o código entra por pull request com CI verde e revisão.
- Mensagens de commit em [Conventional Commits](https://www.conventionalcommits.org/).
- Decisões técnicas novas ou revistas → nova ADR em [`docs/explicacao/adr/`](docs/explicacao/adr/README.md), com o [template MADR](docs/explicacao/adr/template.md).

## Licença

[Apache License 2.0](LICENSE) © 2026 André Gonçalves e João Pires. Quem redistribuir este software, alterado ou não, tem de manter o ficheiro [`NOTICE`](NOTICE).
