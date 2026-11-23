---
status: proposta
date: 2026-11-24
---

# ADR-0040: Perfis de análise estática

## Contexto e problema

Com todas as ferramentas disponíveis, é preciso um valor por defeito e uma forma simples de escolher.

## Fatores de decisão

* simplicidade para quem não conhece as ferramentas
* poucas combinações a testar

## Opções consideradas

* Por defeito a base
* Por defeito todas
* Por defeito nenhuma
* Perfis (`basico`/`recomendado`/`rigoroso`), defeito `recomendado`
* Base + `doctor` lista as restantes

## Resultado da decisão

Opção escolhida: «Perfis (`basico`/`recomendado`/`rigoroso`), defeito `recomendado`», porque simplifica a escolha e os testes; `recomendado` equilibra rigor e velocidade.

| Perfil | Ferramentas |
|---|---|
| `basico` | Spotless, Error Prone + NullAway |
| `recomendado` (por defeito) | `basico` + Checkstyle + SpotBugs |
| `rigoroso` | `recomendado` + Checker Framework + LiquidJava |

- `harness new --analysis-profile <perfil>`; no modo interativo é perguntado, e Enter escolhe `recomendado`.
- `harness new --analysis a,b,c` escolhe ferramentas individualmente.
- Os perfis são definidos no `pack.yaml`; o `.harness.yaml` grava o perfil e a lista de ferramentas resultante.

**Justificação.** Os perfis tornam a escolha simples para quem não conhece as ferramentas e mantêm a flexibilidade para quem conhece. Reduzem as combinações principais a três, que podem ser testadas. O perfil `recomendado` cobre formatação, nulos, estilo e padrões de bugs com um custo de tempo moderado.

### Consequências

* Bom, porque `--analysis` continua disponível
* Mau, porque perfil por defeito tem conflito Spotless/Checkstyle

O perfil por defeito junta Spotless e Checkstyle, que têm de ter regras compatíveis. O SpotBugs torna o `harness check` um pouco mais lento.

### Confirmação

Perfil gravado no `.harness.yaml`.

## Prós e contras das opções

### Por defeito a base

* Bom, porque rápido
* Mau, porque ferramentas extra invisíveis

### Por defeito todas

* Bom, porque rigor máximo
* Mau, porque lento e com conflitos

### Por defeito nenhuma

* Bom, porque nada imposto
* Mau, porque contraria o objetivo

### Perfis (`basico`/`recomendado`/`rigoroso`), defeito `recomendado` (escolhida)

* Bom, porque fácil e flexível; três combinações principais
* Mau, porque mais um conceito

### Base + `doctor` lista as restantes

* Bom, porque visível
* Mau, porque depende do `doctor`

## Mais informação

* Decisão n.º 34b do plano de decisões ([roadmap](../../roadmap.md)).
