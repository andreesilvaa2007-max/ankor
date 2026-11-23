# ADR-0059: Conteúdo do AGENTS.md

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 51

## Contexto

O `AGENTS.md` é o que qualquer agente lê ao começar a trabalhar no projeto. Com pouca informação, o agente desconhece as regras e erra mais; com demasiada, consome contexto e as regras importantes perdem destaque. Cada projeto tem ferramentas e limiares próprios, definidos no `.harness.yaml`.

## Opções consideradas

- só comandos e definição de "feito"
- o anterior + estrutura e convenções
- o anterior + forma de trabalhar e o que fazer quando não consegue
- **o anterior, gerado a partir do `.harness.yaml`**
- o anterior + aviso de desatualização e comando de regeneração

## Decisão

O `AGENTS.md` é gerado a partir de `AGENTS.md.j2` com os valores do `.harness.yaml` e contém:

- comandos (`harness check`, `--fast`, `--json`) e a definição de tarefa concluída;
- estrutura do projeto;
- convenções: Conventional Commits, testes para código novo, quando acrescentar Mockito, seguir `config/checkstyle.xml`;
- forma de trabalhar e o que fazer quando não consegue concluir;
- o que não fazer, com a razão (não enfraquecer testes, não alterar CI nem instruções);
- política para atualizações de dependências que partem o projeto.

Apenas são mencionadas as ferramentas e os limiares ativos no projeto.

Como extensão opcional: o conteúdo gerado fica entre os marcadores `<!-- harness:begin -->` e `<!-- harness:end -->`, com uma secção livre "Notas do projeto" fora deles. O `harness doctor` gera o bloco a partir do `.harness.yaml` atual e avisa se for diferente do existente; `harness regenerate` mostra as diferenças, pede confirmação e reescreve apenas o bloco.

## Justificação

As instruções correspondem exatamente ao projeto. Explicar a razão das regras ajuda o agente a aplicá-las em situações não previstas. Com o `sync`, as instruções acompanham as alterações à configuração e às versões da harness, preservando as notas da equipa.

## Consequências

Sem o `sync`, alterar o `.harness.yaml` manualmente deixa o `AGENTS.md` desatualizado. O `harness regenerate` é executado por pessoas, já que o agente não pode editar este ficheiro.

## Notas

- Nome do comando: `harness regenerate [ficheiro]` (sem argumento regenera todos os blocos gerados desatualizados; mostra o diff e pede confirmação).
