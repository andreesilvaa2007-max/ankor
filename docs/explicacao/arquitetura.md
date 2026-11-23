# Arquitetura

> **Tipo:** explicação ([Diátaxis](https://diataxis.fr/)). Estrutura baseada nas secções relevantes do [arc42](https://arc42.org/).
> **Estado:** desenho — reflete as decisões em [`adr/`](adr/README.md); a implementação ainda não começou.

## 1. Objetivos

A harness cria e mantém projetos de software com práticas de engenharia já montadas e apoia agentes de IA a trabalhar dentro dessas regras.

**Requisitos principais** (do enunciado; detalhe em [`requisitos.md`](requisitos.md)): configuração de novos projetos; ambiente reproduzível e isolado; processo rastreável; build, testes e qualidade automatizados; CI/CD; análise estática e diagnóstico; documentação; apoio a um agente de desenvolvimento.

**Objetivos de qualidade**

| Prioridade | Objetivo | Significa |
|---|---|---|
| 1 | Verificabilidade | "está bom" é decidido por um comando determinístico, igual para pessoa, hook, CI e agente |
| 2 | Reprodutibilidade | mesmo ambiente e mesmas versões em qualquer máquina |
| 3 | Segurança do agente | o agente não publica nada sem verificação nem altera as regras que o avaliam |
| 4 | Extensibilidade | novas linguagens e agentes por configuração, sem alterar o núcleo |

**Partes interessadas:** quem cria e desenvolve projetos; agentes de IA; quem avalia o trabalho (docentes); quem desenvolve a harness.

## 2. Contexto e âmbito

```mermaid
flowchart LR
    P([Pessoa]) -->|harness new / check / task / doctor| H[Harness]
    AG([Agente da pessoa]) -->|harness check / task| H
    H -->|docker compose| D[(Contentor do projeto)]
    D --> AI[Agente em modo headless]
    D --> MV[Maven, JDK, ferramentas de análise]
    H -->|git| G[(Repositório local)]
    H -->|gh| GH[(GitHub: PRs, CI, Releases)]
    MV -->|dependências| MC[(Maven Central)]
    AI -->|API| LLM[(Fornecedor do modelo)]
```

**Dentro do âmbito:** gerar projetos a partir de packs; verificar projetos; orquestrar tarefas de agentes; diagnosticar o ambiente.
**Fora do âmbito:** ser um agente; deployment para servidores (os projetos de terminal fazem entrega contínua de artefactos).

## 3. Estratégia de solução

**Princípios**

- **O LLM propõe, a harness verifica, o humano aprova.** Nada do que um agente produz chega à `main` sem `harness check` e revisão humana.
- **Uma só definição de "está bom":** `harness check`, sempre dentro do contentor.
- **A configuração vive no projeto:** `.harness.yaml`, `Dockerfile`, `compose.yaml` e `mvnw` são versionados em cada projeto.
- **Base determinística, LLM opcional:** templates garantem uma base sempre igual; o LLM só entra em passos opcionais e verificados.

**Tecnologias**

| Para quê | O quê | ADR |
|---|---|---|
| Linguagem da harness | Python (`>=3.12`; versão exata em `.python-version`) | [0004](adr/0004-linguagem-da-propria-harness.md), [0007](adr/0007-versao-de-python.md) |
| Linha de comandos | Click; perguntas com `click.prompt`; saída com Rich | [0005](adr/0005-biblioteca-de-linha-de-comandos.md), [0015](adr/0015-perguntas-e-saida-no-terminal.md) |
| Dependências e instalação | uv (`uv.lock`, `uv tool install`) | [0006](adr/0006-instalacao-e-gestao-de-dependencias.md) |
| Configuração | YAML validado com Pydantic; JSON Schema exportado | [0009](adr/0009-formato-da-configuracao-dos-packs.md), [0010](adr/0010-validacao-dos-packs.md), [0061](adr/0061-documentacao-dos-ficheiros-gerados.md) |
| Templates | Jinja2 nos ficheiros `*.j2` | [0013](adr/0013-motor-de-templates.md) |
| Ambiente | Docker + Compose + devcontainer | [0017](adr/0017-ambiente-isolado.md), [0020](adr/0020-docker-compose.md) |
| CI/CD | GitHub Actions com workflows finos | [0045](adr/0045-plataforma-de-ci.md), [0046](adr/0046-workflows-e-jobs-da-ci.md) |

## 4. Vista de blocos

```mermaid
flowchart TB
    CLI[cli.py<br/>Click: argumentos e opções] --> CMD
    subgraph CMD[commands/]
        NEW[new] & CHECK[check] & TASK[task] & DOC[doctor] & REG[regenerate]
    end
    CMD --> SVC
    CMD --> MOD
    subgraph SVC[services/ — únicos a falar com o exterior]
        GIT[git] & DOCK[docker] & AGT[agent] & TPL[templates] & PK[packs] & OUT[output/logging]
    end
    subgraph MOD[models/ — Pydantic]
        MP[Pack] & MC[ProjectConfig] & MA[AgentAdapter]
    end
    PK --> PACKS[(packs/&lt;lang&gt;/<br/>pack.yaml + template/)]
    AGT --> AGENTS[(agents/&lt;nome&gt;.yaml)]
```

| Bloco | Responsabilidade |
|---|---|
| `cli` | lê argumentos e chama o comando; não tem lógica |
| `commands` | lógica de cada comando, usando serviços |
| `services` | o único sítio que fala com cada ferramenta externa; substituível por mocks nos testes |
| `models` | formato validado de `pack.yaml`, `.harness.yaml` e adaptadores de agentes |
| `packs/` | uma pasta por linguagem (configuração + templates); descobertos automaticamente |
| `agents/` | um adaptador por agente (comando headless, instalação, autenticação, permissões) |

Comandos e opções: [`../referencia/comandos.md`](../referencia/comandos.md). Ficheiros gerados: [`../referencia/projeto-gerado.md`](../referencia/projeto-gerado.md).

## 5. Conceitos transversais

### Fluxo do `harness new`

```mermaid
flowchart LR
    A[argumentos + perguntas] --> B[valida pack] --> C[copia template<br/>Jinja2 nos *.j2] --> D[grava .harness.yaml]
    D --> E[git init + commit] --> F[pre-commit install] --> G[docker build]
    G --> H{--github?}
    H -->|sim| I[gh repo create + push + proteção]
    H -->|não| J
    I --> J[harness check<br/>linha de base verde] --> K{--describe?}
    K -->|sim| L[harness task]
```

Um passo opcional que falhe é reportado com a correção manual; o projeto nunca é apagado.

### Fluxo do `harness task`

```mermaid
sequenceDiagram
    participant P as Pessoa ou agente (profundidade 0)
    participant H as Harness
    participant A as Agente (contentor, profundidade 1)
    P->>H: harness task "…" / --file / --issue
    H->>H: branch agent/<tarefa>; permissões e hooks do agente
    loop até max_attempts ou sem progresso
        H->>A: pedido (template) ou erros (mesma sessão)
        A->>A: edita; hook PostToolUse: check --fast
        A->>H: Stop → harness check
    end
    H->>H: commits com trailers; registo em .harness/tasks/
    alt pessoa presente
        H->>P: diff + guardar / descartar / PR
    else sem pessoa e com GitHub
        H->>P: PR (rascunho se falhou)
    else sem GitHub
        H->>P: branch local + resumo
    end
```

### Outros conceitos

- **Configuração no projeto:** o `.harness.yaml` é a fonte de verdade de cada projeto (limiares de cobertura, perfil de análise, agente); os ficheiros gerados derivam dele e o `harness regenerate` mantém-nos coerentes.
- **Extensibilidade por configuração:** linguagens (`packs/`) e agentes (`agents/`) acrescentam-se com YAML validado.
- **Segurança do agente:** menor privilégio, sem push, sem acesso à memória pessoal, instruções e CI protegidas ([ADR-0057](adr/0057-permissoes-do-agente.md)).
- **Diagnóstico:** `harness doctor`, logs por execução, `--verbose`/`--debug`, `--json` em todos os comandos.
- **Versionamento e release:** SemVer; a tag é a única fonte da versão; changelog gerado; checksums e atestação quando público.

## 6. Decisões

Todas as decisões, com alternativas e prós e contras, estão em [`adr/`](adr/README.md) (formato MADR).

## 7. Riscos e dívida técnica

| Risco | Mitigação |
|---|---|
| Âmbito maior do que o esforço previsto | construção por camadas; extensões opcionais assinaladas |
| Agente com isolamento fraco no devcontainer | permissões do agente; ver [`limitacoes.md`](limitacoes.md) |
| LiquidJava incompatível com Java 21 | confirmar antes de implementar o perfil `rigoroso` |
| Custo/limites do plano do agente em testes | agente simulado nos testes automáticos |
| Dependências novas partirem a harness | CI semanal com versões mais recentes e mínimas |

Limitações assumidas: [`limitacoes.md`](limitacoes.md).
