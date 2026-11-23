# Referência: ficheiros gerados

Uma página por ficheiro que o `harness new` cria (pack Java). Código-fonte de exemplo não está incluído.

> **Estado:** especificação. Os exemplos são ilustrativos e serão substituídos pelo conteúdo real dos templates na implementação.

| Ficheiro | O que é |
|---|---|
| [.harness.yaml](harness-yaml.md) | Ficheiro de configuração do projeto gerado pela harness. |
| [AGENTS.md](agents-md.md) | Instruções em Markdown lidas por agentes de IA (Codex, OpenCode, Cursor e, através do `CLAUDE.md`, Claude Code). |
| [CLAUDE.md](claude-md.md) | Ficheiro de instruções lido pelo Claude Code ao arrancar na pasta do projeto. |
| [.claude/](claude-dir.md) | Pasta de configuração do Claude Code no projeto: comandos personalizados (`/check`, `/task`) e skills. |
| [.harness/prompts/task.md.j2](harness-prompts.md) | Template Jinja2 do pedido que o `harness task` envia ao agente. |
| [.harness/agent-settings.json](harness-agent-settings.md) | Permissões e hooks do agente do `harness task`, gerados em cada tarefa. |
| [.harness/logs/, .harness/tasks/, .harness/profiles/](harness-pastas-geradas.md) | Pastas geradas pela harness com logs de cada execução, registos das tarefas do agente e perfis. |
| [Dockerfile](dockerfile.md) | Receita da imagem Docker do projeto (o que está instalado). |
| [compose.yaml](compose-yaml.md) | Configuração de execução do contentor do projeto (Docker Compose). |
| [.devcontainer/devcontainer.json](devcontainer-json.md) | Configuração do devcontainer: diz ao editor para trabalhar dentro do contentor. |
| [.env](env.md) | Ficheiro opcional, criado pela pessoa, com variáveis secretas (por exemplo, o token do agente). |
| [pom.xml](pom-xml.md) | Configuração do Maven: dependências, plugins e build do projeto Java. |
| [mvnw, mvnw.cmd, .mvn/wrapper/](maven-wrapper.md) | Maven Wrapper: script que descarrega e usa uma versão fixa do Maven. |
| [config/checkstyle.xml](checkstyle-xml.md) | Regras de convenções de código do Checkstyle. |
| [.pre-commit-config.yaml](pre-commit-config.md) | Configuração dos hooks do Git geridos pela ferramenta pre-commit. |
| [.github/workflows/ci.yml, release.yml](workflows.md) | Workflows do GitHub Actions do projeto. |
| [.github/dependabot.yml](dependabot-yml.md) | Configuração do Dependabot. |
| [.github/pull_request_template.md, .github/ISSUE_TEMPLATE/](templates-pr-issues.md) | Templates de pull request e formulários de issues. |
| [LICENSE](license.md) | Texto da licença do projeto (só se for escolhida no `harness new --license`). |
| [README.md](readme.md) | Documento de entrada do projeto. |
| [CHANGELOG.md](changelog.md) | Resumo, por versão, do que mudou. |
| [.gitignore](gitignore.md) | Lista de ficheiros e pastas que o Git ignora. |
| [docs/adr/](docs-adr.md) | Pasta de registos de decisões do projeto gerado, com o template MADR e uma primeira ADR. |
