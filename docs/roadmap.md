# Roadmap

Prazo de entrega: **sexta, 4 de dezembro de 2026, 23h55** — ZIP do repositório Git completo (histórico, branches, tags).

## Calendário

| Datas | Marco |
|---|---|
| 24–25 nov | Terminar as decisões por tomar; proteção da `main`; esqueleto Python (uv, Click, estrutura em camadas) |
| 26–28 nov | Núcleo: `new` (templates, packs, Pydantic, `.harness.yaml`), `check` via compose; pack Java completo; testes da harness → **v0.1.0** |
| 29 nov–1 dez | CI/CD (harness e projetos gerados), `doctor`, `--json`, integração com agentes (`AGENTS.md`, `.claude/`, `task`) → **v0.2.0** |
| 1–2 dez | Pack Python mínimo; extras se houver tempo (`pack create`, MCP, template web) → **v0.3.0** |
| 2–3 dez | Documentação final: utilização, arquitetura, limitações, ADRs, guia "como adicionar uma linguagem" |
| 4 dez | **v1.0.0**, verificação do ZIP, entrega |

## Decisões tomadas

Ver [`adr/README.md`](adr/README.md) (decisões do plano 1–22).

## Decisões por tomar

A numeração continua a do plano e vai para a coluna "Decisão do plano" das ADRs.

**Git e processo**
- [ ] 23 Changelog (manual / gerado / nenhum)
- [ ] 24 Regras de proteção da `main` e revisão de PRs
- [ ] 25 Templates de PR / issues
- [ ] 26 Licença

**Build e dependências (pack Java)**
- [ ] 27 Estrutura do projeto Java gerado (nome de pacote, ficheiros de exemplo)
- [ ] 28 Formato do artefacto (`.jar` simples / "fat jar")
- [ ] 29 Atualização de dependências (Dependabot / Renovate / manual)

**Testes**
- [ ] 30 Framework e bibliotecas de teste Java
- [ ] 31 Cobertura: ferramenta e limiar mínimo
- [ ] 32 Testes de mutação sim/não
- [ ] 33 Testes da própria harness

**Análise estática e qualidade**
- [ ] 34 Ferramentas Java
- [ ] 35 Ferramentas Python da harness
- [ ] 36 Hooks de pre-commit
- [ ] 37 Ordem e comportamento do `harness check`

**CI/CD**
- [ ] 38 Gatilhos e jobs da CI
- [ ] 39 Cache na CI
- [ ] 40 Release dos projetos gerados
- [ ] 41 Release/distribuição da harness

**Diagnóstico**
- [ ] 42 Verificações do `harness doctor`
- [ ] 43 Logs e modo `--verbose`
- [ ] 44 Profiling sim/não

**Agente**
- [ ] 45 Agentes suportados
- [ ] 46 Modo automático (headless)
- [ ] 47 Limite de tentativas check → corrige
- [ ] 48 Credenciais do agente no contentor
- [ ] 49 Permissões do agente
- [ ] 50 Hooks do Claude Code
- [ ] 51 Conteúdo do `AGENTS.md`
- [ ] 52 Registos das tarefas do agente
- [ ] 53 Limites de tempo/custo por tarefa

**Pack Python e extensões**
- [ ] 54 Conteúdo mínimo do pack Python
- [ ] 55 Pasta de packs do utilizador
- [ ] 56 `harness init` para projetos existentes
- [ ] 57 Comandos extra (ex.: `harness shell`)
- [ ] 58 Localização dos packs na harness instalada

**Documentação e organização**
- [ ] 59 Língua do código, docs e mensagens
- [ ] 60 Formato da documentação e das ADRs
- [ ] 61 Nome da ferramenta
- [ ] 62 Divisão de trabalho

## Checklist de entrega

- [ ] Todas as branches existem localmente (`git branch -a`)
- [ ] Tags presentes localmente (`git tag`)
- [ ] O ZIP inclui a pasta `.git`
- [ ] Teste numa pasta limpa: descompactar, `git log --all --oneline`, `git tag`, instalar com uv, `harness new demo --lang java --no-input`
- [ ] O README explica como reproduzir numa máquina só com Git, Docker e uv
