---
status: proposta
date: 2026-11-24
---

# ADR-0057: Permissões do agente

## Contexto e problema

Com o devcontainer partilhado, as permissões são a segunda linha de defesa; em headless não há quem aprove.

## Fatores de decisão

* menor privilégio
* nada publicado sem verificação
* o agente não altera as suas regras nem a memória do utilizador

## Opções consideradas

* Saltar permissões
* Lista de permitidos
* + proibidos explícitos
* + regras só para o agente do task
* + push e PR só pela harness

## Resultado da decisão

Opção escolhida: «+ push e PR só pela harness», porque aplica o menor privilégio e garante pelo desenho que nada chega ao remoto sem verificação.

- A harness gera `.harness/agent-settings.json` e passa-o apenas ao agente do `harness task`; sessões interativas de pessoas no mesmo projeto não são afetadas. As regras específicas de cada agente ficam no seu adaptador.
- **Permitido:** editar ficheiros do projeto; `harness check`; `./mvnw`; `git add`, `git commit`, `git diff`, `git status`.
- **Proibido:** `git push`, `git reset --hard`, `rm -rf`, `curl`, `wget`; ler `.env` e ficheiros de credenciais; alterar `.harness.yaml`, `.github/`, `CLAUDE.md`, `AGENTS.md`, `.claude/` e `.harness/prompts/`.
- O agente faz apenas commits locais. O push e o PR são feitos pela harness, depois do `harness check` ([ADR-0055](0055-limite-de-tentativas-e-fim-da-tarefa.md)).
- **Memória do agente:** a pasta `~/.claude` do anfitrião, onde está a memória pessoal sobre o utilizador, nunca é montada ([ADR-0056](0056-credenciais-do-agente-no-contentor.md)). Qualquer memória criada pelo agente dentro do contentor é descartada no fim de cada tarefa; só as credenciais persistem.

**Justificação.** Aplica o princípio do menor privilégio. Nada chega ao repositório remoto sem verificação, e isso é garantido pelo desenho, não só por regras. O agente não pode desligar as verificações que o avaliam nem reescrever as instruções e a memória que o orientam.

### Consequências

* Bom, porque memória pessoal inacessível; memória do agente descartada por tarefa; instruções protegidas
* Mau, porque alterações às instruções só por pessoas

A lista de ações permitidas pode precisar de ajustes. Alterações legítimas às instruções do projeto têm de ser feitas por uma pessoa.

### Confirmação

Testes do ficheiro de permissões gerado.

## Prós e contras das opções

### Saltar permissões

* Bom, porque nunca bloqueia
* Mau, porque o agente pode tudo, incluindo push

### Lista de permitidos

* Bom, porque menor privilégio
* Mau, porque afinar a lista

### + proibidos explícitos

* Bom, porque duas camadas
* Mau, porque mais configuração

### + regras só para o agente do task

* Bom, porque sessões interativas livres
* Mau, porque dois conjuntos de regras

### + push e PR só pela harness (escolhida)

* Bom, porque garantido pelo desenho

## Mais informação

* Decisão n.º 49 do plano de decisões ([roadmap](../../roadmap.md)).
