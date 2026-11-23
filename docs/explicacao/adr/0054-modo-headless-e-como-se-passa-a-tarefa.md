# ADR-0054: Modo headless e como se passa a tarefa

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 46

## Contexto

No `harness task` o agente corre em modo *headless*: recebe o pedido de uma vez, trabalha sem interação e devolve o resultado (no Claude Code, `claude -p "…" --output-format json`, que inclui um identificador de sessão). É preciso decidir o conteúdo do pedido, de onde vem a tarefa e como se fazem as tentativas seguintes quando o `harness check` falha.

## Opções consideradas

- template de pedido fixo, com uma sessão nova por tentativa
- template de pedido editável no projeto
- tarefa a partir de texto, ficheiro ou issue do GitHub
- continuação da mesma sessão nas tentativas seguintes
- **as três últimas em conjunto**

## Decisão

- O pedido é gerado a partir de `.harness/prompts/task.md.j2`, criado pelo template do pack e editável em cada projeto. Inclui a tarefa, a instrução de ler o `AGENTS.md`, de correr `harness check --json` no fim, de não alterar ficheiros fora do projeto e de usar Conventional Commits.
- A tarefa pode ser dada como texto (`harness task "…"`), ficheiro (`--file`) ou issue (`--issue N`, lida com `gh`). No último caso, o PR inclui `Closes #N`.
- Se o `check` falhar, a tentativa seguinte continua a mesma sessão, enviando apenas os erros. O comando de continuação é um campo opcional do adaptador (`agents/<nome>.yaml`); se não existir, abre-se uma sessão nova com o pedido e os erros.

## Justificação

Cada projeto pode ajustar as instruções ao agente. Partir de uma issue fecha o ciclo issue → tarefa → PR → merge. Continuar a sessão evita que o agente repita abordagens já tentadas e reduz o custo de cada tentativa.

## Consequências

É a opção com mais trabalho; o `--issue` é o de menor prioridade. Continuar a sessão pode manter o agente preso a uma abordagem errada. Um template editado sem cuidado pode piorar o comportamento do agente.
