# Limitações conhecidas

Limitações assumidas conscientemente. Cada uma indica o que se faria a seguir num projeto real.

## Isolamento do agente

O agente corre no mesmo devcontainer que a pessoa ([ADR-0017](adr/0017-ambiente-isolado.md)). O devcontainer partilha a pasta do projeto (com escrita) e as credenciais Git com o host, e os contentores partilham o kernel do host. Um agente que erre ou seja manipulado (*prompt injection*) pode, por exemplo, apagar ficheiros do projeto ou fazer push com as credenciais da pessoa.

**Porquê:** num projeto académico, a conveniência de um só ambiente compensa.
**Próximo passo:** um contentor endurecido para o agente, a partir da mesma imagem (sem credenciais, rede limitada, sem root, sem acesso ao Docker do host), ou uma VM para isolamento total.

## Pack Python mínimo

O pack Python existe para demonstrar a extensibilidade e só cobre o essencial ([ADR-0001](adr/0001-linguagens-dos-projetos-gerados.md)).

## Passos com LLM não são reprodutíveis

`harness task`, `harness new --describe` e `harness pack create` dependem de um LLM e não dão o mesmo resultado duas vezes. São opcionais, verificados por `harness check` e revistos por uma pessoa antes de entrarem na `main` ([ADR-0012](adr/0012-papel-do-llm-na-criacao-de-projetos.md)).

## Dependências declaradas só com mínimos

Uma versão nova de uma dependência pode partir a harness até a CI semanal o detetar ([ADR-0011](adr/0011-versoes-das-dependencias-para-utilizadores.md)).

## Java fixo na versão 21

O template não tem opção de versão de Java; outros projetos têm de editar o seu `Dockerfile` e `pom.xml` ([ADR-0019](adr/0019-versao-de-java-parametrizavel.md)).

## Proteção de branches em repositórios privados

O `harness new --github` configura a proteção da `main`; em repositórios privados isso pode exigir um plano pago do GitHub ([ADR-0016](adr/0016-passos-do-harness-new.md)).

## Testes alterados por agentes

Um agente pode "resolver" um teste que falha apagando-o ou enfraquecendo-o, e o `harness check` fica verde. Por agora não há proteção automática; depende da revisão humana do PR ([ADR-0034](adr/0034-quem-escreve-os-testes.md)).

**Próximo passo:** fazer o `check` falhar quando o agente altera ou apaga testes existentes, com uma exceção explícita (`--allow-test-changes`) destacada no PR.

## Sem testes de mutação

A qualidade dos testes só é medida pela cobertura, que não deteta testes sem verificações ([ADR-0037](adr/0037-testes-de-mutacao.md)).

**Próximo passo:** PIT incremental na CI dos PRs, com limiar configurável no `.harness.yaml`.

## Agentes não testados

Só o Claude Code é testado. Os adaptadores de Codex e OpenCode são exemplos e podem não funcionar ([ADR-0053](adr/0053-agentes-suportados.md)).
