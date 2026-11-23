---
status: proposta
date: 2026-11-24
---

# ADR-0064: Documentação geral e arquitetura

## Contexto e problema

A documentação cresceu sem organização. Diátaxis, The Good Docs Project e arc42 são referências reconhecidas.

## Fatores de decisão

* cada leitor encontra o que precisa
* diagramas versionados

## Opções consideradas

* Só Diátaxis
* Diátaxis + Good Docs
* arc42 completo
* Diátaxis + Good Docs + arc42 reduzido
* + diagramas Mermaid

## Resultado da decisão

Opção escolhida: «+ diagramas Mermaid», porque frameworks reconhecidas e diagramas versionados.

```
docs/
├── tutorial/     # aprender: primeiro projeto
├── guias/        # tarefas: adicionar linguagem, login do agente, usar harness task…
├── referencia/   # consultar: comandos, .harness.yaml, ficheiros gerados
└── explicacao/   # compreender: arquitetura, limitações, adr/
```

- Cada página segue o template do The Good Docs Project para o seu tipo.
- A arquitetura usa as secções do arc42 relevantes: objetivos, contexto e âmbito, estratégia de solução, vista de blocos, conceitos transversais, decisões (ligação às ADRs) e riscos.
- Os diagramas de contexto e de blocos são escritos em Mermaid.

**Justificação.** Cada leitor encontra o tipo de documento de que precisa, e as frameworks usadas são reconhecidas. Diagramas em texto ficam versionados e podem ser revistos como código.

### Consequências

* Mau, porque ligações a atualizar

As pastas atuais de `docs/` têm de ser reorganizadas e as ligações atualizadas.

### Confirmação

`docs/` com `tutorial/`, `guias/`, `referencia/`, `explicacao/`.

## Prós e contras das opções

### Só Diátaxis

* Bom, porque organização clara
* Mau, porque sem templates por página

### Diátaxis + Good Docs

* Bom, porque templates por tipo
* Mau, porque arquitetura sem estrutura

### arc42 completo

* Bom, porque arquitetura completa
* Mau, porque 12 secções, exagerado

### Diátaxis + Good Docs + arc42 reduzido

* Bom, porque equilíbrio
* Mau, porque sem diagramas

### + diagramas Mermaid (escolhida)

* Bom, porque diagramas em texto revistos em diffs
* Mau, porque reorganizar pastas

## Mais informação

* Decisão n.º 60d do plano de decisões ([roadmap](../../roadmap.md)).
