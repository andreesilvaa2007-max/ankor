# Referência: ficheiros de um projeto gerado (pack Java)

> **Estado:** especificação. Reflete as decisões em [`../explicacao/adr/`](../explicacao/adr/); tem de ser atualizada quando os templates mudarem.

Página detalhada de cada ficheiro (o que é, para que serve, exemplo): [`ficheiros/`](ficheiros/README.md). Para cada ficheiro: de onde vem, quem o deve editar depois de criado e se o agente do `harness task` o pode alterar ([ADR-0057](../explicacao/adr/0057-permissoes-do-agente.md)).

**Origem:** *template* = gerado com Jinja2 a partir de um `*.j2` (preenchido com o `.harness.yaml`); *cópia* = copiado sem alterações; *gerado* = criado por um comando noutro momento.

## Configuração da harness e do agente

| Ficheiro | Origem | Para quê | Quem edita | Agente pode alterar? | ADR |
|---|---|---|---|---|---|
| [`.harness.yaml`](ficheiros/harness-yaml.md) | template | configuração do projeto ([referência](harness-yaml.md)) | equipa | não | [0014](../explicacao/adr/0014-interacao-do-harness-new.md) |
| [`AGENTS.md`](ficheiros/agents-md.md) | template | instruções para qualquer agente | bloco gerado: harness; "Notas do projeto": equipa | não | [0059](../explicacao/adr/0059-conteudo-do-agents-md.md) |
| [`CLAUDE.md`](ficheiros/claude-md.md) | cópia | importa o `AGENTS.md` (`@AGENTS.md`) | ninguém | não | [0023](../explicacao/adr/0023-como-o-agente-conhece-e-usa-a-harness.md) |
| [`.claude/`](ficheiros/claude-dir.md) | cópia | comandos (`/check`, `/task`) e skills do Claude Code | equipa | não | [0023](../explicacao/adr/0023-como-o-agente-conhece-e-usa-a-harness.md) |
| [`.harness/prompts/task.md.j2`](ficheiros/harness-prompts.md) | cópia | template do pedido enviado ao agente | equipa | não | [0054](../explicacao/adr/0054-modo-headless-e-como-se-passa-a-tarefa.md) |
| [`.harness/agent-settings.json`](ficheiros/harness-agent-settings.md) | gerado (em cada `task`) | permissões e hooks do agente | ninguém (regenerado) | não | [0057](../explicacao/adr/0057-permissoes-do-agente.md), [0058](../explicacao/adr/0058-hooks-do-claude-code.md) |
| [`.harness/logs/`, `.harness/tasks/`, `.harness/profiles/`](ficheiros/harness-pastas-geradas.md) | gerado | logs, registos de tarefas | ninguém | — | [0051](../explicacao/adr/0051-logs-e-modos-verbose-e-debug.md), [0060](../explicacao/adr/0060-registos-das-tarefas-do-agente.md) |

## Ambiente

| Ficheiro | Origem | Para quê | Quem edita | Agente pode alterar? | ADR |
|---|---|---|---|---|---|
| [`Dockerfile`](ficheiros/dockerfile.md) | template | imagem (Java 21, git, Node, agente, utilizador não-root) | equipa | sim | [0018](../explicacao/adr/0018-imagem-base.md) |
| [`compose.yaml`](ficheiros/compose-yaml.md) | template | execução: pasta montada, cache Maven, limites, credenciais do agente | equipa | sim | [0020](../explicacao/adr/0020-docker-compose.md) |
| [`.devcontainer/devcontainer.json`](ficheiros/devcontainer-json.md) | template | editor dentro do contentor | equipa | sim | [0017](../explicacao/adr/0017-ambiente-isolado.md) |
| [`.env`](ficheiros/env.md) | — (opcional, criado pela pessoa) | token do agente | pessoa | não (leitura proibida) | [0056](../explicacao/adr/0056-credenciais-do-agente-no-contentor.md) |

## Build, código e testes

| Ficheiro | Origem | Para quê | Quem edita | Agente pode alterar? | ADR |
|---|---|---|---|---|---|
| [`pom.xml`](ficheiros/pom-xml.md) | template | build Maven; plugins conforme `analysis.tools`; versão `${revision}`; limiares `${coverage.*}` | equipa | sim | [0029](../explicacao/adr/0029-estrutura-do-projeto-java-gerado.md), [0048](../explicacao/adr/0048-release-dos-projetos-gerados.md) |
| [`mvnw`, `mvnw.cmd`, `.mvn/wrapper/`](ficheiros/maven-wrapper.md) | cópia | Maven com versão fixa no projeto | ninguém | sim | [0018](../explicacao/adr/0018-imagem-base.md) |
| `src/main/java/<pacote>/Main.java`, `Calculadora.java` | template | exemplo (substituído com `--describe`) | equipa / agente | sim | [0029](../explicacao/adr/0029-estrutura-do-projeto-java-gerado.md) |
| `src/test/java/<pacote>/CalculadoraTest.java` | template | teste de exemplo (JUnit 5, parametrizado, AssertJ) | equipa / agente | sim | [0033](../explicacao/adr/0033-framework-e-bibliotecas-de-teste-java.md) |
| [`config/checkstyle.xml`](ficheiros/checkstyle-xml.md) | cópia | convenções de código da equipa (sem formatação) | equipa | sim | [0041](../explicacao/adr/0041-conflitos-entre-ferramentas-e-combinacoes-testadas.md) |

## Processo, CI e documentação

| Ficheiro | Origem | Para quê | Quem edita | Agente pode alterar? | ADR |
|---|---|---|---|---|---|
| [`.pre-commit-config.yaml`](ficheiros/pre-commit-config.md) | template | hooks do Git conforme `analysis.tools` | equipa | sim | [0043](../explicacao/adr/0043-hooks-de-pre-commit.md) |
| [`.github/workflows/ci.yml`, `release.yml`](ficheiros/workflows.md) | template | CI e release | equipa | não | [0046](../explicacao/adr/0046-workflows-e-jobs-da-ci.md), [0048](../explicacao/adr/0048-release-dos-projetos-gerados.md) |
| [`.github/dependabot.yml`](ficheiros/dependabot-yml.md) | cópia | atualizações de dependências | equipa | não | [0031](../explicacao/adr/0031-atualizacao-de-dependencias.md) |
| [`.github/pull_request_template.md`, `.github/ISSUE_TEMPLATE/`](ficheiros/templates-pr-issues.md) | cópia | templates de PR e issues | equipa | não | [0027](../explicacao/adr/0027-templates-de-pr-e-issues.md) |
| [`LICENSE`](ficheiros/license.md) | template (só se `license` ≠ `none`) | licença do projeto | equipa | sim | [0028](../explicacao/adr/0028-licenca-e-visibilidade.md) |
| [`README.md`](ficheiros/readme.md) | template | documentação do projeto | equipa | sim | — |
| [`CHANGELOG.md`](ficheiros/changelog.md) | gerado (git-cliff, em cada release) | changelog | ninguém | sim | [0026](../explicacao/adr/0026-changelog.md) |
| [`docs/adr/`](ficheiros/docs-adr.md) | template | ADRs do próprio projeto (MADR) | equipa | sim | [0062](../explicacao/adr/0062-template-das-adrs.md) |
| [`.gitignore`](ficheiros/gitignore.md) | cópia | inclui `.env`, `.harness/logs/`, `.harness/tasks/`, `.harness/profiles/`, `target/` | equipa | sim | — |

> **Nota:** do `.gitignore` saem só as subpastas geradas de `.harness/`, não a pasta inteira, porque `.harness/prompts/` é versionado.
