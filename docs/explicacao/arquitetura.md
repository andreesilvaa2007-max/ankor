# Arquitetura

> Estado: desenho. Reflete as decisões registadas em [`adr/`](adr/). Partes ainda por decidir estão assinaladas e listadas em [`../roadmap.md`](../roadmap.md).

## Princípios

- **O LLM propõe, a harness verifica, o humano aprova.** Nada do que um agente produz entra na `main` sem verificações determinísticas (testes, análise estática, validação) e revisão humana.
- **Uma só definição de "está bom":** `harness check`, igual para pessoa, hook, CI e agente, sempre dentro do contentor.
- **A configuração vive no projeto:** `.harness.yaml`, `Dockerfile`, `compose.yaml`, `mvnw` ficam versionados no Git de cada projeto, em vez de escondidos no código da harness.
- **Base determinística, LLM opcional:** os templates garantem uma base sempre igual; o LLM só entra em passos opcionais e verificados ([ADR-0012](adr/0012-papel-do-llm-na-criacao-de-projetos.md)).

## Tecnologias

| Para quê | O quê | ADR |
|---|---|---|
| Linguagem da harness | Python (`>=3.12`; versão exata em `.python-version`) | [0004](adr/0004-linguagem-da-propria-harness.md), [0007](adr/0007-versao-de-python.md) |
| Linha de comandos | Click | [0005](adr/0005-biblioteca-de-linha-de-comandos.md) |
| Dependências / instalação | uv (`uv.lock`, `uv tool install`) | [0006](adr/0006-instalacao-e-gestao-de-dependencias.md), [0011](adr/0011-versoes-das-dependencias-para-utilizadores.md) |
| Configuração dos packs | YAML (`yaml.safe_load`) validado com Pydantic | [0009](adr/0009-formato-da-configuracao-dos-packs.md), [0010](adr/0010-validacao-dos-packs.md) |
| Templates | Jinja2 só em ficheiros `*.j2` | [0013](adr/0013-motor-de-templates.md) |
| Perguntas / saída | `click.prompt` + Rich (✓/✗, tabelas) | [0015](adr/0015-perguntas-e-saida-no-terminal.md) |
| Ambiente | Docker + Compose + devcontainer | [0017](adr/0017-ambiente-isolado.md), [0018](adr/0018-imagem-base.md), [0020](adr/0020-docker-compose.md) |

## Estrutura do repositório (prevista)

```
.
├── pyproject.toml            # dependências (mínimos) e entry point `harness = "harness.cli:main"`
├── uv.lock                   # versões exatas testadas
├── .python-version
├── src/harness/
│   ├── cli.py                # Click: comandos e opções; só delega
│   ├── commands/             # new.py, check.py, task.py, doctor.py, pack.py
│   ├── services/             # git.py, docker.py, agent.py, templates.py, packs.py, output.py
│   └── models/               # Pydantic: Pack (pack.yaml), ProjectConfig (.harness.yaml)
├── packs/                    # um diretório por linguagem: só configuração + templates
│   ├── java/
│   │   ├── pack.yaml
│   │   └── template/         # *.j2 preenchidos com Jinja2; restantes copiados
│   └── python/               # 2.º exemplo mínimo
├── tests/
├── docs/
├── AGENTS.md  CLAUDE.md      # instruções para agentes que desenvolvem a própria harness
└── .github/workflows/
```

Onde ficam os packs depois de instalada a harness: por decidir.

### Camadas

- **`cli`** — lê argumentos e chama o comando.
- **`commands`** — lógica de cada comando, usando serviços.
- **`services`** — o único sítio que fala com cada ferramenta externa (`git`, `docker compose`, agente, Jinja2). Permite testar os comandos com *mocks*.
- **`models`** — formato validado dos ficheiros de configuração.
- **`packs`** — fora do código Python; descobertos automaticamente. Adicionar uma linguagem = criar uma pasta com `pack.yaml` + templates ([ADR-0008](adr/0008-organizacao-do-codigo.md)).

## Projeto gerado (pack Java)

```
notas/
├── .harness.yaml             # pack, opções escolhidas, harness_version
├── AGENTS.md                 # regras e comandos para qualquer agente
├── CLAUDE.md                 # @AGENTS.md
├── .claude/                  # comandos (/check, /task), skills, hooks
├── Dockerfile                # eclipse-temurin:21-jdk + git + Node + Claude Code + utilizador não-root
├── compose.yaml              # serviço app: pasta montada, cache Maven, limites
├── .devcontainer/devcontainer.json
├── pom.xml  mvnw  mvnw.cmd  .mvn/wrapper/
├── src/main/java/…           # programa de terminal de exemplo
├── src/test/java/…
├── .pre-commit-config.yaml   # inclui verificação de Conventional Commits
├── .github/workflows/        # CI e release
├── README.md  .gitignore
```

Descrição de cada ficheiro (origem, quem edita, se o agente o pode alterar): [`referencia/projeto-gerado.md`](../referencia/projeto-gerado.md). Campos do `.harness.yaml`: [`referencia/harness-yaml.md`](../referencia/harness-yaml.md).

## Comandos

| Comando | O que faz |
|---|---|
| `harness new <nome> [--lang java] [--github] [--describe "…"] [--no-input] [--no-git] [--no-docker] [--skip-check]` | gera o projeto a partir do pack; pergunta o que faltar; grava `.harness.yaml`; git init + commit; hooks; docker build; GitHub opcional; `check` final |
| `harness check [--json]` | verifica o projeto dentro do contentor (`docker compose run --rm app …`) |
| `harness task "<descrição>" [--json]` | orquestra uma tarefa de um agente até um PR |
| `harness doctor [--json]` | diagnostica o ambiente e o projeto (incl. diferença de versão da harness) |
| `harness pack create <lang>` | *(extra)* o agente gera um rascunho de pack, validado e revisto por um humano |

Todos os comandos têm saída para humanos (Rich) e `--json` para agentes e CI.

### `harness new`

```
argumentos + perguntas ─▶ valida o pack (Pydantic)
  ─▶ copia o template (Jinja2 nos *.j2) ─▶ grava .harness.yaml
  ─▶ git init + commit "chore: projeto gerado pela harness vX.Y.Z"
  ─▶ pre-commit install ─▶ docker build
  ─▶ [--github] gh repo create + push + proteção da main
  ─▶ harness check (linha de base verde)
  ─▶ [--describe] harness task "<descrição>"
  ─▶ mensagem final, incluindo "Agentes: leiam <projeto>/AGENTS.md"
```

Se um passo opcional falhar, a harness avisa e diz como fazer à mão; nunca apaga o projeto. O `check` final prova que o template e o ambiente funcionam e dá uma linha de base verde ([ADR-0016](adr/0016-passos-do-harness-new.md)).

### `harness task`

```
pessoa (ou o seu agente, se HARNESS_TASK_DEPTH = 0)
 └─▶ harness task "adiciona média das notas"
      ├─ cria a branch agent/<tarefa>
      ├─ lança o agente no contentor (HARNESS_TASK_DEPTH=1)
      │    └─ o agente lê AGENTS.md, edita, os hooks dão feedback, corre harness check
      ├─ harness check ── falhou? ─▶ devolve os erros ao agente (limite de tentativas: por decidir)
      ├─ commit(s) em Conventional Commits com trailers Harness-Task / Agent
      └─ PR ─▶ CI ─▶ revisão humana ─▶ main
```

Um agente pode chamar `harness task` (delegar), mas o agente interno não pode delegar outra vez: profundidade máxima 1 ([ADR-0022](adr/0022-agente-a-chamar-harness-task.md)).

## Integração com agentes

| Ponto | O que o agente faz |
|---|---|
| `AGENTS.md`, `CLAUDE.md` (`@AGENTS.md`), `.claude/` | lê as regras; usa `/check` e `/task` |
| `--json` | lê resultados estruturados sem ambiguidade |
| `harness task` | faz uma tarefa completa, verificada, até PR |
| `harness new --describe` | cria o código inicial do domínio |
| `harness pack create` | *(extra)* rascunho de pack para uma linguagem nova |
| Servidor MCP | *(extra opcional)* ferramentas nativas para agentes |

Um `CLAUDE.md` criado a meio de uma sessão não é garantidamente carregado pelo agente; por isso a saída do `harness new` indica explicitamente o `AGENTS.md` a ler ([ADR-0023](adr/0023-como-o-agente-conhece-e-usa-a-harness.md)).

## Processo

- **GitHub Flow** — `main` sempre funcional; branches curtas tipificadas; PR com CI verde + revisão ([ADR-0021](adr/0021-modelo-de-branches.md)).
- **Conventional Commits** verificados por hook e na CI ([ADR-0024](adr/0024-mensagens-de-commit.md)).
- **SemVer**, com a versão da harness gravada em cada projeto gerado ([ADR-0025](adr/0025-versionamento.md)).
