---
status: proposta
date: 2026-11-23
---

# ADR-0017: Ambiente isolado

## Contexto e problema

O enunciado pede um ambiente reproduzível e isolado (sandbox, contentor ou VM). O ambiente serve a pessoa (incluindo o editor) e o agente.

## Fatores de decisão

* reprodutibilidade
* mesmo ambiente no terminal, editor, CI e agente
* esforço adequado a um projeto académico

## Opções consideradas

* Docker
* Podman
* VM com Vagrant
* Nix
* Docker + devcontainer
* Devcontainer para pessoas + sandbox endurecida para o agente

## Resultado da decisão

Opção escolhida: «Docker + devcontainer», porque dá um só ambiente para todos; num projeto académico, a conveniência compensa o isolamento mais fraco.

Docker + devcontainer, usado pelo humano e pelo agente.

**Justificação.** O mesmo ambiente no terminal, no editor, na CI e para o agente. Funciona no VS Code, no JetBrains e no Codespaces. Num projeto académico, a conveniência compensa.

### Consequências

* Bom, porque sem "funciona no meu PC", nem no editor
* Mau, porque o agente não está fortemente isolado (limitação assumida)

O devcontainer partilha a pasta e as credenciais Git com o host, e os contentores partilham o kernel. O agente não está fortemente isolado. Num projeto real: contentor endurecido (sem credenciais, rede limitada, sem root) ou VM.

### Confirmação

O teste ponta a ponta corre `harness check` no contentor.

## Prós e contras das opções

### Docker

* Bom, porque padrão da indústria, dado no Guião 2, suportado na CI
* Mau, porque daemon como root; editor fora do contentor

### Podman

* Bom, porque sem root nem daemon
* Mau, porque diferenças subtis de permissões e rede

### VM com Vagrant

* Bom, porque isolamento mais forte (kernel próprio)
* Mau, porque lenta, pesada, difícil na CI

### Nix

* Bom, porque reprodutibilidade rigorosa
* Mau, porque curva de aprendizagem; não isola

### Docker + devcontainer (escolhida)

* Bom, porque mesmo ambiente também no editor e no Codespaces
* Mau, porque o devcontainer partilha pasta e credenciais Git com o anfitrião

### Devcontainer para pessoas + sandbox endurecida para o agente

* Bom, porque isolamento forte para o agente
* Mau, porque mais trabalho

## Mais informação

* Decisão n.º 15 do plano de decisões ([roadmap](../../roadmap.md)).
