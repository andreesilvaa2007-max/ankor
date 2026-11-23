# Roadmap

## Decisões tomadas

Ver [`explicacao/adr/README.md`](explicacao/adr/README.md) (decisões do plano 1–23).

## Decisões por tomar

A numeração continua a do plano e vai para a coluna "Decisão do plano" das ADRs.

**Git e processo**
- [x] 23 Changelog → ADR-0026
- [ ] 24 Regras de proteção da `main` e revisão de PRs — adiada
- [x] 25 Templates de PR / issues → ADR-0027
- [x] 26 Licença → ADR-0028

**Build e dependências (pack Java)**
- [x] 27 Estrutura do projeto Java gerado (nome de pacote, ficheiros de exemplo) → ADR-0029
- [x] 28 Formato do artefacto (`.jar` simples / "fat jar") → ADR-0030
- [x] 29 Atualização de dependências (Dependabot / Renovate / manual) → ADR-0031
- [x] 29b Política quando uma atualização de dependência parte o projeto → ADR-0032

**Testes**
- [x] 30 Framework e bibliotecas de teste Java → ADR-0033
- [x] 30b Quem escreve os testes e proteção dos testes existentes → ADR-0034
- [x] 31 Cobertura: ferramenta e limiar mínimo → ADR-0035
- [x] 31b Como se definem os limiares de cobertura ao criar o projeto → ADR-0036
- [x] 32 Testes de mutação sim/não → ADR-0037
- [x] 33 Testes da própria harness → ADR-0038

**Análise estática e qualidade**
- [x] 34 Ferramentas Java → ADR-0039
- [x] 34b Ferramentas de análise ativas por defeito e como se escolhem → ADR-0040
- [x] 34c Conflitos entre ferramentas e combinações testadas no e2e → ADR-0041
- [x] 35 Ferramentas Python da harness → ADR-0042
- [x] 36 Hooks de pre-commit → ADR-0043
- [x] 37 Ordem e comportamento do `harness check` → ADR-0044

**CI/CD**
- [x] 38a Plataforma de CI → ADR-0045
- [x] 38b Gatilhos, workflows e jobs da CI → ADR-0046
- [x] 39 Cache na CI → ADR-0047
- [x] 40 Release dos projetos gerados → ADR-0048
- [x] 41 Release/distribuição da harness → ADR-0049

**Diagnóstico**
- [x] 42 Verificações do `harness doctor` → ADR-0050
- [x] 43 Logs e modo `--verbose` → ADR-0051
- [x] 44 Profiling sim/não → ADR-0052
- [ ] 44b `harness profile` — decidir depois do Guião 9 (30 nov)

**Agente**
- [x] 45 Agentes suportados → ADR-0053
- [x] 46 Modo automático (headless) → ADR-0054
- [x] 47 Limite de tentativas check → corrige → ADR-0055
- [x] 48 Credenciais do agente no contentor → ADR-0056
- [x] 49 Permissões do agente → ADR-0057
- [x] 50 Hooks do Claude Code → ADR-0058
- [x] 51 Conteúdo do `AGENTS.md` → ADR-0059
- [x] 52 Registos das tarefas do agente → ADR-0060
- [ ] 53 Limites de tempo/custo por tarefa

**Pack Python e extensões**
- [ ] 54 Conteúdo mínimo do pack Python
- [ ] 55 Pasta de packs do utilizador
- [ ] 56 `harness init` para projetos existentes
- [ ] 57 Comandos extra (ex.: `harness shell`)
- [ ] 58 Localização dos packs na harness instalada
- [ ] 63 Dogfooding: a harness gere o próprio repositório

**Documentação e organização**
- [ ] 59 Língua do código, docs e mensagens
- [x] 60a Documentação dos ficheiros gerados (na harness) → ADR-0061
- [x] 60b Template das ADRs → ADR-0062
- [x] 60c Template do README → ADR-0063
- [x] 60d Documentação geral e arquitetura → ADR-0064
- [ ] 60e Publicar a documentação como site (ex.: MkDocs) ou só Markdown no repo
- [ ] 61 Nome da ferramenta

## Checklist de entrega

- [ ] Todas as branches existem localmente (`git branch -a`)
- [ ] Tags presentes localmente (`git tag`)
- [ ] O ZIP inclui a pasta `.git`
- [ ] Teste numa pasta limpa: descompactar, `git log --all --oneline`, `git tag`, instalar com uv, `harness new demo --lang java --no-input`
- [ ] O README explica como reproduzir numa máquina só com Git, Docker e uv
