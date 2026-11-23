# Referência: `.harness.yaml`

> **Estado:** especificação. O formato final é definido pelo modelo Pydantic `ProjectConfig` (`src/harness/models/`) durante a implementação; esta página tem de ser atualizada em conjunto com ele.

O `.harness.yaml` fica na raiz de cada projeto gerado e é versionado no Git. É escrito pelo `harness new` com as escolhas feitas na criação e lido pelos outros comandos (`check`, `task`, `doctor`). Regista como o projeto foi criado e configura o seu comportamento.

## Exemplo

```yaml
harness_version: 0.3.0          # versão da harness que gerou o projeto
created_at: 2026-11-24T15:30:00Z

project:
  name: notas
  package: pt.ulisboa.fc.notas

pack: java
license: none                   # mit | apache-2.0 | gpl-3.0 | none

analysis:
  profile: recomendado          # basico | recomendado | rigoroso | personalizado
  tools: [spotless, nullaway, checkstyle, spotbugs]

coverage:
  lines: 80                     # percentagem mínima de linhas
  branches: 70                  # percentagem mínima de ramos

agent:
  name: claude                  # adaptador em agents/<nome>.yaml
  max_attempts: 3

github:
  enabled: true
  repo: dono/notas
```

## Campos

| Campo | Tipo | Definido por | Usado por | Pode ser editado à mão? | ADR |
|---|---|---|---|---|---|
| `harness_version` | texto (SemVer) | `harness new` | `doctor` (aviso de versão diferente), `sync` | não | [0025](../explicacao/adr/0025-versionamento.md) |
| `created_at` | data/hora ISO 8601 | `harness new` | rastreabilidade | não | [0014](../explicacao/adr/0014-interacao-do-harness-new.md) |
| `project.name` | texto | `harness new <nome>` | templates (`artifactId`, README, `AGENTS.md`) | não recomendado | [0029](../explicacao/adr/0029-estrutura-do-projeto-java-gerado.md) |
| `project.package` | texto (pacote Java) | `--package` / pergunta | templates (`groupId`, pastas) | não recomendado | [0029](../explicacao/adr/0029-estrutura-do-projeto-java-gerado.md) |
| `pack` | texto | `--lang` / pergunta | todos os comandos (escolhe o pack) | não | [0008](../explicacao/adr/0008-organizacao-do-codigo.md) |
| `license` | `mit` \| `apache-2.0` \| `gpl-3.0` \| `none` | `--license` / pergunta (defeito `none`) | templates (`LICENSE`, `pom.xml`, README) | não recomendado | [0028](../explicacao/adr/0028-licenca-e-visibilidade.md) |
| `analysis.profile` | `basico` \| `recomendado` \| `rigoroso` \| `personalizado` | `--analysis-profile` / pergunta (defeito `recomendado`); `personalizado` quando se usa `--analysis` | `check`, templates (`pom.xml`, pre-commit, `AGENTS.md`) | sim (seguido de regeneração) | [0040](../explicacao/adr/0040-perfis-de-analise-estatica.md) |
| `analysis.tools` | lista | derivada do perfil ou de `--analysis` | idem | sim (seguido de regeneração) | [0039](../explicacao/adr/0039-ferramentas-de-analise-estatica-java.md) |
| `coverage.lines` | inteiro 0–100 | `--coverage-lines` / pergunta (defeito do pack) | `check` (passa ao Maven com `-D`), `AGENTS.md` | sim | [0035](../explicacao/adr/0035-cobertura-de-testes.md), [0036](../explicacao/adr/0036-definir-os-limiares-de-cobertura-ao-criar-o-projeto.md) |
| `coverage.branches` | inteiro 0–100 | `--coverage-branches` / pergunta | idem | sim | idem |
| `agent.name` | texto | defeito da harness | `task` (escolhe o adaptador) | sim | [0053](../explicacao/adr/0053-agentes-suportados.md) |
| `agent.max_attempts` | inteiro ≥ 1 | defeito 3 | `task` | sim | [0055](../explicacao/adr/0055-limite-de-tentativas-e-fim-da-tarefa.md) |
| `github.enabled` / `github.repo` | booleano / `dono/nome` | `--github` | `new`, `task` (PR), `doctor` | sim | [0016](../explicacao/adr/0016-passos-do-harness-new.md) |

## Regras

- Validado com Pydantic sempre que um comando o lê; um campo em falta ou inválido dá um erro claro com o nome do campo.
- O agente do `harness task` **não pode** alterá-lo ([ADR-0057](../explicacao/adr/0057-permissoes-do-agente.md)).
- Alterar campos que geram ficheiros (por exemplo `analysis.*`) deixa esses ficheiros desatualizados até serem regenerados; o `harness doctor` avisa no caso do `AGENTS.md` ([ADR-0059](../explicacao/adr/0059-conteudo-do-agents-md.md)).
