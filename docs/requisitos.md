# Requisitos do enunciado → solução

| Requisito | Como é cumprido | Estado |
|---|---|---|
| Configuração de novos projetos | `harness new`: templates por pack, `.harness.yaml`, git/hooks/docker/GitHub automáticos, `check` final | desenhado |
| Ambiente de execução reproduzível e isolado (sandbox, contentor ou VM) | `Dockerfile` + `compose.yaml` + devcontainer; Maven Wrapper; `uv.lock` e `.python-version` na harness | desenhado |
| Gestão de código-fonte e processo rastreável | GitHub Flow, PRs, proteção da `main`, Conventional Commits verificados, trailers nos commits do agente, SemVer, `harness_version` em cada projeto | desenhado |
| Automatização de build, dependências, testes e qualidade | Maven via `mvnw`; `harness check` único; ferramentas de teste/cobertura | ferramentas por decidir |
| Integração contínua e entrega/deployment contínuo | GitHub Actions; entrega contínua por tags (o `.jar` é publicado); CI semanal de dependências. Deployment contínuo não se aplica a um programa de terminal | detalhes por decidir |
| Análise estática, regras de qualidade, diagnóstico | validação Pydantic dos packs; `harness doctor`; `--json`; ferramentas de análise estática | ferramentas por decidir |
| Documentação de utilização, arquitetura, limitações e decisões | `README.md`, [`arquitetura.md`](arquitetura.md), [`limitacoes.md`](limitacoes.md), [`adr/`](adr/) | em curso |
| Apoio a um agente de desenvolvimento | `AGENTS.md`/`CLAUDE.md`/`.claude/`, `--json`, `harness task`, `--describe`, devcontainer | desenhado |
