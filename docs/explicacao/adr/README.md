# Registos de decisões (ADRs)

Cada decisão técnica relevante fica registada num ficheiro próprio, no formato **[MADR](https://adr.github.io/madr/)** (*Markdown Any Decision Records*), com as secções traduzidas: contexto e problema, fatores de decisão, opções consideradas, resultado, consequências, confirmação e prós e contras de cada opção.

- **Template:** [`template.md`](template.md).
- **Estados:** `proposta` → `aceite` (após revisão) → `obsoleta` ou `substituída por ADR-XXXX`. As ADRs não se apagam: uma decisão revista dá origem a uma ADR nova que a substitui.
- **Nova ADR:** copiar o template, com o número seguinte.
- A coluna "Decisão do plano" refere a numeração de [`../../roadmap.md`](../../roadmap.md).

| ADR | Decisão do plano | Título | Estado |
|---|---|---|---|
| [0001](0001-linguagens-dos-projetos-gerados.md) | 1a | Linguagens dos projetos gerados | Proposta |
| [0002](0002-tipo-de-aplicacao-java-gerada.md) | 1b | Tipo de aplicação Java gerada | Proposta |
| [0003](0003-papel-do-agente.md) | 2 | Papel do agente | Proposta |
| [0004](0004-linguagem-da-propria-harness.md) | 3 | Linguagem da própria harness | Proposta |
| [0005](0005-biblioteca-de-linha-de-comandos.md) | 4 | Biblioteca de linha de comandos | Proposta |
| [0006](0006-instalacao-e-gestao-de-dependencias.md) | 5 | Instalação e gestão de dependências | Proposta |
| [0007](0007-versao-de-python.md) | 6 | Versão de Python | Proposta |
| [0008](0008-organizacao-do-codigo.md) | 7 | Organização do código | Proposta |
| [0009](0009-formato-da-configuracao-dos-packs.md) | 8 | Formato da configuração dos packs | Proposta |
| [0010](0010-validacao-dos-packs.md) | 9 | Validação dos packs | Proposta |
| [0011](0011-versoes-das-dependencias-para-utilizadores.md) | 10 | Versões das dependências para utilizadores | Proposta |
| [0012](0012-papel-do-llm-na-criacao-de-projetos.md) | 11a | Papel do LLM na criação de projetos | Proposta |
| [0013](0013-motor-de-templates.md) | 11b | Motor de templates | Proposta |
| [0014](0014-interacao-do-harness-new.md) | 12 | Interação do `harness new` | Proposta |
| [0015](0015-perguntas-e-saida-no-terminal.md) | 13 | Perguntas e saída no terminal | Proposta |
| [0016](0016-passos-do-harness-new.md) | 14 | Passos do `harness new` | Proposta |
| [0017](0017-ambiente-isolado.md) | 15 | Ambiente isolado | Proposta |
| [0018](0018-imagem-base.md) | 16 | Imagem base | Proposta |
| [0019](0019-versao-de-java-parametrizavel.md) | 16b | Versão de Java parametrizável? | Proposta |
| [0020](0020-docker-compose.md) | 17 | Docker Compose | Proposta |
| [0021](0021-modelo-de-branches.md) | 18 | Modelo de branches | Proposta |
| [0022](0022-agente-a-chamar-harness-task.md) | 19 | Agente a chamar `harness task` | Proposta |
| [0023](0023-como-o-agente-conhece-e-usa-a-harness.md) | 20 | Como o agente conhece e usa a harness | Proposta |
| [0024](0024-mensagens-de-commit.md) | 21 | Mensagens de commit | Proposta |
| [0025](0025-versionamento.md) | 22 | Versionamento | Proposta |
| [0026](0026-changelog.md) | 23 | Changelog | Proposta |
| [0027](0027-templates-de-pr-e-issues.md) | 25 | Templates de PR e issues | Proposta |
| [0028](0028-licenca-e-visibilidade.md) | 26 | Licença e visibilidade | Proposta |
| [0029](0029-estrutura-do-projeto-java-gerado.md) | 27 | Estrutura do projeto Java gerado | Proposta |
| [0030](0030-formato-do-artefacto-java.md) | 28 | Formato do artefacto Java | Proposta |
| [0031](0031-atualizacao-de-dependencias.md) | 29 | Atualização de dependências | Proposta |
| [0032](0032-politica-quando-uma-atualizacao-parte-o-projeto.md) | 29b | Política quando uma atualização parte o projeto | Proposta |
| [0033](0033-framework-e-bibliotecas-de-teste-java.md) | 30 | Framework e bibliotecas de teste Java | Proposta |
| [0034](0034-quem-escreve-os-testes.md) | 30b | Quem escreve os testes | Proposta |
| [0035](0035-cobertura-de-testes.md) | 31 | Cobertura de testes | Proposta |
| [0036](0036-definir-os-limiares-de-cobertura-ao-criar-o-projeto.md) | 31b | Definir os limiares de cobertura ao criar o projeto | Proposta |
| [0037](0037-testes-de-mutacao.md) | 32 | Testes de mutação | Proposta |
| [0038](0038-testes-da-propria-harness.md) | 33 | Testes da própria harness | Proposta |
| [0039](0039-ferramentas-de-analise-estatica-java.md) | 34 | Ferramentas de análise estática Java | Proposta |
| [0040](0040-perfis-de-analise-estatica.md) | 34b | Perfis de análise estática | Proposta |
| [0041](0041-conflitos-entre-ferramentas-e-combinacoes-testadas.md) | 34c | Conflitos entre ferramentas e combinações testadas | Proposta |
| [0042](0042-ferramentas-de-qualidade-python-da-harness.md) | 35 | Ferramentas de qualidade Python da harness | Proposta |
| [0043](0043-hooks-de-pre-commit.md) | 36 | Hooks de pre-commit | Proposta |
| [0044](0044-comportamento-do-harness-check.md) | 37 | Comportamento do harness check | Proposta |
| [0045](0045-plataforma-de-ci.md) | 38a | Plataforma de CI | Proposta |
| [0046](0046-workflows-e-jobs-da-ci.md) | 38b | Workflows e jobs da CI | Proposta |
| [0047](0047-cache-na-ci.md) | 39 | Cache na CI | Proposta |
| [0048](0048-release-dos-projetos-gerados.md) | 40 | Release dos projetos gerados | Proposta |
| [0049](0049-release-e-distribuicao-da-harness.md) | 41 | Release e distribuição da harness | Proposta |
| [0050](0050-verificacoes-do-harness-doctor.md) | 42 | Verificações do harness doctor | Proposta |
| [0051](0051-logs-e-modos-verbose-e-debug.md) | 43 | Logs e modos verbose e debug | Proposta |
| [0052](0052-profiling.md) | 44 | Profiling | Proposta |
| [0053](0053-agentes-suportados.md) | 45 | Agentes suportados | Proposta |
| [0054](0054-modo-headless-e-como-se-passa-a-tarefa.md) | 46 | Modo headless e como se passa a tarefa | Proposta |
| [0055](0055-limite-de-tentativas-e-fim-da-tarefa.md) | 47 | Limite de tentativas e fim da tarefa | Proposta |
| [0056](0056-credenciais-do-agente-no-contentor.md) | 48 | Credenciais do agente no contentor | Proposta |
| [0057](0057-permissoes-do-agente.md) | 49 | Permissões do agente | Proposta |
| [0058](0058-hooks-do-claude-code.md) | 50 | Hooks do Claude Code | Proposta |
| [0059](0059-conteudo-do-agents-md.md) | 51 | Conteúdo do AGENTS.md | Proposta |
| [0060](0060-registos-das-tarefas-do-agente.md) | 52 | Registos das tarefas do agente | Proposta |
| [0061](0061-documentacao-dos-ficheiros-gerados.md) | 60a | Documentação dos ficheiros gerados | Proposta |
| [0062](0062-template-das-adrs.md) | 60b | Template das ADRs | Proposta |
| [0063](0063-template-do-readme.md) | 60c | Template do README | Proposta |
| [0064](0064-documentacao-geral-e-arquitetura.md) | 60d | Documentação geral e arquitetura | Proposta |
