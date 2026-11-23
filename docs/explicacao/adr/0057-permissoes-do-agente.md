# ADR-0057: Permissões do agente

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 49

## Contexto

O agente do `harness task` corre no mesmo devcontainer usado por pessoas ([ADR-0017](0017-ambiente-isolado.md)), por isso as permissões são a segunda linha de defesa. Em modo headless não há ninguém para aprovar pedidos, e as regras têm de ser definidas antes. As instruções e a memória do agente também o orientam e não devem poder ser alteradas por ele.

## Opções consideradas

- saltar todas as verificações de permissão
- lista de ações permitidas
- o anterior + lista explícita de ações proibidas
- o anterior, com regras aplicadas apenas ao agente do `harness task`
- **o anterior + push e PR feitos apenas pela harness**

## Decisão

- A harness gera `.harness/agent-settings.json` e passa-o apenas ao agente do `harness task`; sessões interativas de pessoas no mesmo projeto não são afetadas. As regras específicas de cada agente ficam no seu adaptador.
- **Permitido:** editar ficheiros do projeto; `harness check`; `./mvnw`; `git add`, `git commit`, `git diff`, `git status`.
- **Proibido:** `git push`, `git reset --hard`, `rm -rf`, `curl`, `wget`; ler `.env` e ficheiros de credenciais; alterar `.harness.yaml`, `.github/`, `CLAUDE.md`, `AGENTS.md`, `.claude/` e `.harness/prompts/`.
- O agente faz apenas commits locais. O push e o PR são feitos pela harness, depois do `harness check` ([ADR-0055](0055-limite-de-tentativas-e-fim-da-tarefa.md)).
- **Memória do agente:** a pasta `~/.claude` do anfitrião, onde está a memória pessoal sobre o utilizador, nunca é montada ([ADR-0056](0056-credenciais-do-agente-no-contentor.md)). Qualquer memória criada pelo agente dentro do contentor é descartada no fim de cada tarefa; só as credenciais persistem.

## Justificação

Aplica o princípio do menor privilégio. Nada chega ao repositório remoto sem verificação, e isso é garantido pelo desenho, não só por regras. O agente não pode desligar as verificações que o avaliam nem reescrever as instruções e a memória que o orientam.

## Consequências

A lista de ações permitidas pode precisar de ajustes. Alterações legítimas às instruções do projeto têm de ser feitas por uma pessoa.
