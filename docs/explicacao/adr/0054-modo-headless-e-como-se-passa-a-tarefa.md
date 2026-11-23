---
status: proposta
date: 2026-11-24
---

# ADR-0054: Modo headless e como se passa a tarefa

## Contexto e problema

No `harness task`, o agente corre sem interface; é preciso definir o pedido, a origem da tarefa e as tentativas seguintes.

## Fatores de decisão

* instruções ajustáveis por projeto
* ciclo issue → PR rastreável
* menos tentativas repetidas

## Opções consideradas

* Template fixo, sessão nova por tentativa
* Template editável no projeto
* Tarefa de texto, ficheiro ou issue
* Continuação de sessão

## Resultado da decisão

Opções escolhidas: «Template editável no projeto», «Tarefa de texto, ficheiro ou issue», «Continuação de sessão», porque junta flexibilidade, rastreabilidade e eficiência; o `--issue` é o de menor prioridade.

- O pedido é gerado a partir de `.harness/prompts/task.md.j2`, criado pelo template do pack e editável em cada projeto. Inclui a tarefa, a instrução de ler o `AGENTS.md`, de correr `harness check --json` no fim, de não alterar ficheiros fora do projeto e de usar Conventional Commits.
- A tarefa pode ser dada como texto (`harness task "…"`), ficheiro (`--file`) ou issue (`--issue N`, lida com `gh`). No último caso, o PR inclui `Closes #N`.
- Se o `check` falhar, a tentativa seguinte continua a mesma sessão, enviando apenas os erros. O comando de continuação é um campo opcional do adaptador (`agents/<nome>.yaml`); se não existir, abre-se uma sessão nova com o pedido e os erros.

**Justificação.** Cada projeto pode ajustar as instruções ao agente. Partir de uma issue fecha o ciclo issue → tarefa → PR → merge. Continuar a sessão evita que o agente repita abordagens já tentadas e reduz o custo de cada tentativa.

### Consequências

* Bom, porque `resume` opcional no adaptador
* Mau, porque opção mais trabalhosa

É a opção com mais trabalho; o `--issue` é o de menor prioridade. Continuar a sessão pode manter o agente preso a uma abordagem errada. Um template editado sem cuidado pode piorar o comportamento do agente.

### Confirmação

Teste com agente simulado das três origens.

## Prós e contras das opções

### Template fixo, sessão nova por tentativa

* Bom, porque previsível
* Mau, porque o agente esquece o que tentou

### Template editável no projeto (escolhida)

* Bom, porque cada equipa ajusta
* Mau, porque template mal editado piora

### Tarefa de texto, ficheiro ou issue (escolhida)

* Bom, porque fecha a issue no merge
* Mau, porque depende do `gh`

### Continuação de sessão (escolhida)

* Bom, porque corrige mais depressa
* Mau, porque pode prender a uma má abordagem

## Mais informação

* Decisão n.º 46 do plano de decisões ([roadmap](../../roadmap.md)).
