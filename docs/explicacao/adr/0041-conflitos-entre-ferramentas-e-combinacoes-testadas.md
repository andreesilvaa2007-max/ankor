---
status: proposta
date: 2026-11-24
---

# ADR-0041: Conflitos entre ferramentas e combinações testadas

## Contexto e problema

Spotless e Checkstyle podem contradizer-se; NullAway e Checker sobrepõem-se nos nulos.

## Fatores de decisão

* responsabilidades sem sobreposição
* convenções da equipa
* PRs rápidos

## Opções consideradas

* Checkstyle com `google_checks`
* Checkstyle sem formatação, regras do projeto
* Checker substitui NullAway no `rigoroso`
* Checker sem verificador de nulos
* e2e: `recomendado` em PRs, três perfis semanalmente

## Resultado da decisão

Opções escolhidas: «Checkstyle sem formatação, regras do projeto», «Checker sem verificador de nulos», «e2e: `recomendado` em PRs, três perfis semanalmente», porque cada ferramenta tem uma responsabilidade e as convenções pertencem à equipa.

- A formatação é exclusiva do Spotless. O Checkstyle verifica apenas convenções (nomes, imports, tamanho de métodos, Javadoc). Como essas convenções variam de equipa para equipa, pertencem ao projeto: o template gera um `config/checkstyle.xml` inicial mínimo, sem regras de formatação, para ser ajustado por quem cria o projeto. O `AGENTS.md` indica aos agentes que o sigam.
- No perfil `rigoroso`, o Checker Framework corre outros verificadores (por exemplo, Index e Regex) e não o de nulos, que fica com o NullAway.
- O teste ponta a ponta corre o perfil `recomendado` em cada PR; os três perfis correm na CI semanal. Combinações livres com `--analysis` não são testadas.

**Justificação.** Cada ferramenta tem uma responsabilidade sem sobreposição. As convenções de código são decisão de cada equipa, não da harness. Os PRs mantêm-se rápidos e todos os perfis são verificados regularmente.

### Consequências

* Mau, porque combinações livres não testadas

Um perfil partido pode demorar até uma semana a ser detetado. O `checkstyle.xml` inicial não pode conter regras que choquem com o Spotless.

### Confirmação

Workflow semanal testa os três perfis.

## Prós e contras das opções

### Checkstyle com `google_checks`

* Bom, porque alinhado com google-java-format
* Mau, porque verificações repetidas

### Checkstyle sem formatação, regras do projeto (escolhida)

* Bom, porque divisão limpa; convenções definidas pela equipa
* Mau, porque ficheiro inicial a manter sem regras de formatação

### Checker substitui NullAway no `rigoroso`

* Bom, porque um só verificador
* Mau, porque perfil deixa de ser cumulativo

### Checker sem verificador de nulos (escolhida)

* Bom, porque sem sobreposição; perfil cumulativo
* Mau, porque configuração a explicar

### e2e: `recomendado` em PRs, três perfis semanalmente (escolhida)

* Bom, porque PRs rápidos, todos os perfis verificados
* Mau, porque até uma semana para detetar um perfil partido

## Mais informação

* Decisão n.º 34c do plano de decisões ([roadmap](../../roadmap.md)).
