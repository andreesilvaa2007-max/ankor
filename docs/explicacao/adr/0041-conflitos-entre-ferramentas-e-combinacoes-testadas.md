# ADR-0041: Conflitos entre ferramentas e combinações testadas

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 34c

## Contexto

Algumas ferramentas disponíveis sobrepõem-se ([ADR-0039](0039-ferramentas-de-analise-estatica-java.md), [ADR-0040](0040-perfis-de-analise-estatica.md)): o Spotless formata o código e o Checkstyle pode ter regras de formatação diferentes; o NullAway e o Checker Framework verificam ambos nulos. Também é preciso decidir que combinações o teste ponta a ponta cobre.

## Opções consideradas

Spotless vs Checkstyle:
- Checkstyle com `google_checks.xml`, alinhado com google-java-format
- **Checkstyle sem regras de formatação, com regras definidas pelo projeto**
- configuração Sun com Spotless em estilo Palantir

NullAway vs Checker Framework:
- no perfil `rigoroso`, o Checker substitui o NullAway
- **no perfil `rigoroso`, o Checker corre sem o verificador de nulos**
- proibir a combinação

Combinações testadas:
- só o perfil `recomendado`
- os três perfis em cada PR
- **`recomendado` em cada PR e os três perfis na CI semanal**

## Decisão

- A formatação é exclusiva do Spotless. O Checkstyle verifica apenas convenções (nomes, imports, tamanho de métodos, Javadoc). Como essas convenções variam de equipa para equipa, pertencem ao projeto: o template gera um `config/checkstyle.xml` inicial mínimo, sem regras de formatação, para ser ajustado por quem cria o projeto. O `AGENTS.md` indica aos agentes que o sigam.
- No perfil `rigoroso`, o Checker Framework corre outros verificadores (por exemplo, Index e Regex) e não o de nulos, que fica com o NullAway.
- O teste ponta a ponta corre o perfil `recomendado` em cada PR; os três perfis correm na CI semanal. Combinações livres com `--analysis` não são testadas.

## Justificação

Cada ferramenta tem uma responsabilidade sem sobreposição. As convenções de código são decisão de cada equipa, não da harness. Os PRs mantêm-se rápidos e todos os perfis são verificados regularmente.

## Consequências

Um perfil partido pode demorar até uma semana a ser detetado. O `checkstyle.xml` inicial não pode conter regras que choquem com o Spotless.
