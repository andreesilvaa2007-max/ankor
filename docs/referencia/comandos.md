# Referência: comandos

> **Estado:** especificação; a sintaxe final é a do `harness --help` após a implementação.

Todos os comandos aceitam `--json` (saída estruturada), `--verbose` e `--debug`. O nível de log também pode ser definido com `HARNESS_LOG_LEVEL`.

## `harness new <nome>`

Cria um projeto a partir de um pack. Pergunta o que faltar, a menos que se use `--no-input`.

| Opção | Valor por defeito | Descrição | ADR |
|---|---|---|---|
| `--lang <pack>` | pergunta | linguagem (pack) | [0008](../explicacao/adr/0008-organizacao-do-codigo.md) |
| `--package <pacote>` | derivado do nome | pacote Java | [0029](../explicacao/adr/0029-estrutura-do-projeto-java-gerado.md) |
| `--license mit\|apache-2.0\|gpl-3.0\|none` | `none` | licença do projeto | [0028](../explicacao/adr/0028-licenca-e-visibilidade.md) |
| `--analysis-profile basico\|recomendado\|rigoroso` | `recomendado` | perfil de análise estática | [0040](../explicacao/adr/0040-perfis-de-analise-estatica.md) |
| `--analysis a,b,c` | — | ferramentas individuais | [0039](../explicacao/adr/0039-ferramentas-de-analise-estatica-java.md) |
| `--coverage-lines N`, `--coverage-branches N` | 80, 70 | limiares de cobertura | [0036](../explicacao/adr/0036-definir-os-limiares-de-cobertura-ao-criar-o-projeto.md) |
| `--github` | desligado | cria repositório no GitHub, faz push e protege a `main` | [0016](../explicacao/adr/0016-passos-do-harness-new.md) |
| `--describe "…"` | — | o agente cria o código do domínio (via `harness task`) | [0012](../explicacao/adr/0012-papel-do-llm-na-criacao-de-projetos.md) |
| `--no-input` | — | nunca pergunta | [0014](../explicacao/adr/0014-interacao-do-harness-new.md) |
| `--no-git`, `--no-docker`, `--skip-check` | — | desligam passos | [0016](../explicacao/adr/0016-passos-do-harness-new.md) |

## `harness check`

Verifica o projeto dentro do contentor. Passos independentes correm todos; os dependentes de um passo falhado ficam `saltado`. Mostra a duração de cada passo e compara com execuções anteriores.

| Opção | Descrição | ADR |
|---|---|---|
| `--fast` | só passos rápidos (usado pelo hook `pre-commit`) | [0044](../explicacao/adr/0044-comportamento-do-harness-check.md) |
| `--step <nome>` | um só passo | idem |

## `harness task "<descrição>"`

Orquestra uma tarefa de um agente até um PR (ou branch local). Indisponível sem agente.

| Opção | Descrição | ADR |
|---|---|---|
| `--file <ficheiro>`, `--issue <N>` | outra origem da tarefa | [0054](../explicacao/adr/0054-modo-headless-e-como-se-passa-a-tarefa.md) |
| `--agent <nome>` | adaptador a usar | [0053](../explicacao/adr/0053-agentes-suportados.md) |
| `--max-attempts N` | limite de tentativas (defeito no `.harness.yaml`) | [0055](../explicacao/adr/0055-limite-de-tentativas-e-fim-da-tarefa.md) |
| `--branch <branch>` | trabalhar sobre uma branch existente | [0032](../explicacao/adr/0032-politica-quando-uma-atualizacao-parte-o-projeto.md) |
| `--list`, `--clean` | *(extensão opcional)* listar e limpar tarefas | [0055](../explicacao/adr/0055-limite-de-tentativas-e-fim-da-tarefa.md) |

## `harness doctor`

Diagnostica sistema, projeto, Git, agente e recursos, com a correção sugerida para cada falha. `--fix` *(extensão opcional)* aplica correções seguras. ([ADR-0050](../explicacao/adr/0050-verificacoes-do-harness-doctor.md))

## `harness regenerate [ficheiro]`

*(Extensão opcional.)* Regenera os blocos gerados desatualizados (por agora, o do `AGENTS.md`), mostrando o diff e pedindo confirmação. ([ADR-0059](../explicacao/adr/0059-conteudo-do-agents-md.md))

## `harness agent login`

Faz o login do agente dentro do contentor e guarda as credenciais num volume próprio. ([ADR-0056](../explicacao/adr/0056-credenciais-do-agente-no-contentor.md))

## `harness pack create <lang>`

*(Extra.)* O agente gera um rascunho de pack para uma linguagem nova, validado e revisto por uma pessoa. ([ADR-0012](../explicacao/adr/0012-papel-do-llm-na-criacao-de-projetos.md))
