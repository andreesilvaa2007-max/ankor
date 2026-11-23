# Software Engineering Harness

Ferramenta de linha de comandos (`harness`) que **cria e mantém projetos de software com as práticas de engenharia já montadas** — ambiente reproduzível em contentor, build, testes, análise estática, hooks, CI/CD e instruções para agentes de IA — e que **apoia agentes de desenvolvimento** (Claude Code, Codex, OpenCode…) a trabalhar dentro dessas regras.

Projeto da unidade curricular de Práticas de Engenharia de Software (FCUL, 2026/2027).

> **Estado:** em planeamento. As decisões técnicas estão a ser registadas em [`docs/explicacao/adr/`](docs/explicacao/adr/); a implementação ainda não começou. Ver [`docs/roadmap.md`](docs/roadmap.md).

## A ideia

Uma *harness* é o "arnês" à volta de um projeto: tudo o que não é código de negócio mas garante que o código é construído, testado e verificado **sempre da mesma maneira** — por uma pessoa, pela CI ou por um agente.

> **O LLM propõe, a harness verifica, o humano aprova.**

```
harness new notas --lang java     # cria um projeto Java com tudo configurado
cd notas
harness check                     # verifica o projeto dentro do contentor
harness task "adiciona o cálculo da média"   # um agente faz a tarefa → check → PR para revisão
harness doctor                    # diagnostica o ambiente e o projeto
```

## O que um projeto gerado traz

- **Ambiente isolado e reproduzível:** `Dockerfile` (Java 21 + ferramentas), `compose.yaml` e `.devcontainer/` — o mesmo ambiente no terminal, no editor, na CI e para o agente.
- **Build e dependências:** Maven com Maven Wrapper (`mvnw`), versão fixa no projeto.
- **Testes, cobertura e análise estática** *(ferramentas a decidir)*.
- **Processo rastreável:** Git com GitHub Flow, Conventional Commits verificados por hook, SemVer, proteção da `main`.
- **CI/CD:** GitHub Actions — verificação em cada PR e entrega contínua por tags.
- **Apoio a agentes:** `AGENTS.md`, `CLAUDE.md`, comandos e skills em `.claude/`, saída `--json` em todos os comandos.
- **`.harness.yaml`:** regista como o projeto foi criado e com que versão da harness.

## Arquitetura (resumo)

- Escrita em **Python**, com Click (linha de comandos), Pydantic (validação), Jinja2 (templates) e Rich (saída); gerida e instalada com **uv**.
- Organizada em camadas: `cli` → `commands` → `services` (git, docker, agente, templates).
- Cada linguagem suportada é um **pack** — uma pasta com `pack.yaml` + templates. Adicionar uma linguagem não exige alterar o núcleo. Pack principal: **Java (Maven)**; 2.º exemplo mínimo: Python.

Detalhes em [`docs/explicacao/arquitetura.md`](docs/explicacao/arquitetura.md).

## Documentação

| Documento | Conteúdo |
|---|---|
| [`docs/explicacao/arquitetura.md`](docs/explicacao/arquitetura.md) | estrutura, comandos, fluxos, integração com agentes |
| [`docs/referencia/harness-yaml.md`](docs/referencia/harness-yaml.md) | campos do `.harness.yaml` de cada projeto |
| [`docs/referencia/projeto-gerado.md`](docs/referencia/projeto-gerado.md) | cada ficheiro do projeto gerado: origem, quem edita, se o agente pode alterar |
| [`docs/explicacao/requisitos.md`](docs/explicacao/requisitos.md) | como cada requisito do enunciado é cumprido |
| [`docs/explicacao/adr/`](docs/explicacao/adr/) | registo das decisões técnicas (contexto, alternativas, justificação) |
| [`docs/explicacao/limitacoes.md`](docs/explicacao/limitacoes.md) | limitações conhecidas e assumidas |
| [`docs/roadmap.md`](docs/roadmap.md) | decisões por tomar, checklist de entrega |

## Instalação e utilização

*A preencher quando houver uma primeira versão (`v0.1.0`).* Requisitos previstos: Git, Docker e [uv](https://docs.astral.sh/uv/).

## Contribuir

- GitHub Flow: branches curtas (`feat/`, `fix/`, `docs/`, `ci/`…) a partir da `main`; tudo entra por **pull request** com CI verde e revisão.
- Mensagens de commit em [Conventional Commits](https://www.conventionalcommits.org/) (`feat: …`, `fix: …`, `docs: …`).
- Decisões técnicas novas ou alteradas → nova ADR em `docs/explicacao/adr/`.

## Licença

[Apache License 2.0](LICENSE). Quem redistribuir este software, alterado ou não, tem de manter o ficheiro [`NOTICE`](NOTICE) com a atribuição de autoria.
