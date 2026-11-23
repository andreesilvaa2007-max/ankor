---
status: proposta
date: 2026-11-24
---

# ADR-0050: Verificações do harness doctor

## Contexto e problema

O `doctor` diagnostica o ambiente e o projeto. A harness funciona sem agente, exceto `task` e `--describe`.

## Fatores de decisão

* diagnóstico completo
* extensível
* agente opcional

## Opções consideradas

* Só sistema
* Sistema + projeto + Git
* Todos os grupos
* + `--fix`
* Todos + verificações por pack + `--json`

## Resultado da decisão

Opção escolhida: «Todos + verificações por pack + `--json`», porque diagnóstico completo e extensível; a falta de agente é um aviso, não uma falha.

| Grupo | Verificações |
|---|---|
| Sistema | Docker instalado e a correr, `docker compose`, git, uv, `gh` (se usado) |
| Projeto | `.harness.yaml` válido, pack existente, versão da harness, imagem construída |
| Git | repositório, hooks instalados, remoto, alterações pendentes |
| Agente | agente instalado no contentor e com sessão iniciada |
| Recursos | espaço em disco, memória disponível para o Docker |

- Cada falha mostra a correção sugerida.
- Cada pack pode declarar verificações próprias no `pack.yaml`.
- `--json` devolve o resultado estruturado.
- A falta de agente é um **aviso**, não uma falha: "agente não disponível — `harness task` e `harness new --describe` não podem ser usados". O `harness task` mostra a mesma mensagem e termina sem efeitos.
- `--fix`, aplicando apenas correções seguras e não destrutivas, é uma extensão opcional.

**Justificação.** Diagnóstico completo e extensível pela mesma via que o resto da harness (configuração dos packs). A saída estruturada permite a um agente diagnosticar o ambiente. Tratar o agente como opcional permite usar a harness sem conta num serviço de IA.

### Consequências

* Bom, porque cada falha com correção sugerida
* Mau, porque `--fix` é uma extensão opcional

Mais verificações para implementar e testar e mais um campo no `pack.yaml`.

### Confirmação

Testes com ambiente simulado (Docker parado, hooks em falta).

## Prós e contras das opções

### Só sistema

* Bom, porque resolve o caso comum
* Mau, porque projeto, Git e agente de fora

### Sistema + projeto + Git

* Bom, porque quase tudo
* Mau, porque agente de fora

### Todos os grupos

* Bom, porque completo
* Mau, porque mais verificações

### + `--fix`

* Bom, porque corrige o que é seguro
* Mau, porque risco de correções erradas

### Todos + verificações por pack + `--json` (escolhida)

* Bom, porque extensível; agente pode diagnosticar-se
* Mau, porque campo extra no `pack.yaml`

## Mais informação

* Decisão n.º 42 do plano de decisões ([roadmap](../../roadmap.md)).
