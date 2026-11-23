---
status: proposta
date: 2026-11-24
---

# ADR-0059: Conteúdo do AGENTS.md

## Contexto e problema

O `AGENTS.md` é o que o agente sabe do projeto; pouca informação faz errar, demasiada gasta contexto.

## Fatores de decisão

* instruções exatas por projeto
* nunca desatualizadas
* notas da equipa preservadas

## Opções consideradas

* Comandos + "feito"
* + estrutura e convenções
* + como trabalhar e quando encalha
* Gerado do `.harness.yaml`
* + aviso no `doctor` e `harness regenerate`

## Resultado da decisão

Opções escolhidas: «Gerado do `.harness.yaml`», «+ aviso no `doctor` e `harness regenerate`», porque as instruções correspondem ao projeto e acompanham alterações à configuração.

O `AGENTS.md` é gerado a partir de `AGENTS.md.j2` com os valores do `.harness.yaml` e contém:

- comandos (`harness check`, `--fast`, `--json`) e a definição de tarefa concluída;
- estrutura do projeto;
- convenções: Conventional Commits, testes para código novo, quando acrescentar Mockito, seguir `config/checkstyle.xml`;
- forma de trabalhar e o que fazer quando não consegue concluir;
- o que não fazer, com a razão (não enfraquecer testes, não alterar CI nem instruções);
- política para atualizações de dependências que partem o projeto.

Apenas são mencionadas as ferramentas e os limiares ativos no projeto.

Como extensão opcional: o conteúdo gerado fica entre os marcadores `<!-- harness:begin -->` e `<!-- harness:end -->`, com uma secção livre "Notas do projeto" fora deles. O `harness doctor` gera o bloco a partir do `.harness.yaml` atual e avisa se for diferente do existente; `harness regenerate` mostra as diferenças, pede confirmação e reescreve apenas o bloco.

**Justificação.** As instruções correspondem exatamente ao projeto. Explicar a razão das regras ajuda o agente a aplicá-las em situações não previstas. Com o `sync`, as instruções acompanham as alterações à configuração e às versões da harness, preservando as notas da equipa.

### Consequências

* Bom, porque marcadores `<!-- harness:begin/end -->` e secção "Notas do projeto"
* Mau, porque `regenerate` é uma extensão opcional

Sem o `sync`, alterar o `.harness.yaml` manualmente deixa o `AGENTS.md` desatualizado. O `harness regenerate` é executado por pessoas, já que o agente não pode editar este ficheiro.

### Confirmação

Teste do template com vários perfis.

## Prós e contras das opções

### Comandos + "feito"

* Bom, porque curto
* Mau, porque agente desconhece convenções

### + estrutura e convenções

* Bom, porque segue regras à primeira
* Mau, porque mais longo

### + como trabalhar e quando encalha

* Bom, porque menos tentativas perdidas
* Mau, porque tem de ser bem escrito

### Gerado do `.harness.yaml` (escolhida)

* Bom, porque exato para cada projeto
* Mau, porque desatualiza se o `.harness.yaml` mudar

### + aviso no `doctor` e `harness regenerate` (escolhida)

* Bom, porque nunca mente ao agente
* Mau, porque comando novo

## Mais informação

* Decisão n.º 51 do plano de decisões ([roadmap](../../roadmap.md)).
* Nome do comando: `harness regenerate [ficheiro]` (sem argumento regenera todos os blocos gerados desatualizados; mostra o diff e pede confirmação).
