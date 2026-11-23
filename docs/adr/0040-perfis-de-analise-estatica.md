# ADR-0040: Perfis de análise estática

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 34b

## Contexto

Com todas as ferramentas de análise disponíveis ([ADR-0039](0039-ferramentas-de-analise-estatica-java.md)), é preciso decidir o que fica ativo por defeito e como se escolhe, sem obrigar quem cria um projeto a conhecer cada ferramenta.

## Opções consideradas

- por defeito, Spotless + NullAway
- por defeito, todas
- por defeito, nenhuma
- **perfis predefinidos, mantendo a escolha ferramenta a ferramenta**
- por defeito a base, e o `harness doctor` lista as restantes

Para o perfil por defeito: `basico`, **`recomendado`**, `rigoroso`.

## Decisão

| Perfil | Ferramentas |
|---|---|
| `basico` | Spotless, Error Prone + NullAway |
| `recomendado` (por defeito) | `basico` + Checkstyle + SpotBugs |
| `rigoroso` | `recomendado` + Checker Framework + LiquidJava |

- `harness new --analysis-profile <perfil>`; no modo interativo é perguntado, e Enter escolhe `recomendado`.
- `harness new --analysis a,b,c` escolhe ferramentas individualmente.
- Os perfis são definidos no `pack.yaml`; o `.harness.yaml` grava o perfil e a lista de ferramentas resultante.

## Justificação

Os perfis tornam a escolha simples para quem não conhece as ferramentas e mantêm a flexibilidade para quem conhece. Reduzem as combinações principais a três, que podem ser testadas. O perfil `recomendado` cobre formatação, nulos, estilo e padrões de bugs com um custo de tempo moderado.

## Consequências

O perfil por defeito junta Spotless e Checkstyle, que têm de ter regras compatíveis. O SpotBugs torna o `harness check` um pouco mais lento.
