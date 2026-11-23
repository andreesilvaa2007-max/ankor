# ADR-0055: Limite de tentativas e fim da tarefa

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 47

## Contexto

Sem limite, uma tarefa que o agente não consegue concluir consome recursos indefinidamente. O agente trabalha numa branch própria, por isso a `main` nunca é alterada; a questão é o que fazer a essa branch no fim. A [ADR-0003](0003-papel-do-agente.md) assumia que o resultado é sempre um PR, mas a ligação ao GitHub é opcional ([ADR-0016](0016-passos-do-harness-new.md)). Uma pergunta no terminal bloqueia quando ninguém está a responder, por exemplo quando a tarefa é iniciada por outro agente.

## Opções consideradas

Limite:
- fixo, 3 tentativas
- configurável
- paragem quando não há progresso
- **configurável + paragem quando não há progresso**

Fim da tarefa:
- sempre um PR (rascunho se falhou)
- sempre uma pergunta no terminal
- sempre a branch local com um resumo
- **conforme a situação**
- o anterior + `--list` e `--clean`

## Decisão

- `max_attempts` no `.harness.yaml` (por defeito 3) e `--max-attempts N` no comando.
- A tarefa pára antes do limite se a lista de erros do `harness check --json` (ficheiro e linha) for igual à da tentativa anterior.
- No fim, com sucesso ou falha:
  - **com uma pessoa a responder:** mostra `git diff --stat` e os erros restantes e pergunta se a branch é guardada, descartada, vista em detalhe ou, havendo GitHub, enviada como PR;
  - **sem ninguém a responder** (`--no-input`, chamada por um agente, sem terminal): havendo GitHub, abre um PR (em rascunho se o `check` falhou); caso contrário, guarda a branch local com um resumo em `.harness/tasks/<id>.md`.
- `harness task --list` e `--clean` são extensões opcionais.

## Justificação

Funciona com e sem repositório remoto e com e sem uma pessoa presente, sem nunca bloquear nem perder trabalho. Parar quando não há progresso evita gastar tentativas sem efeito. Corrige a suposição da ADR-0003.

## Consequências

Mais caminhos de execução para implementar e testar. Sem `--clean`, as branches locais de tarefas podem acumular-se.
