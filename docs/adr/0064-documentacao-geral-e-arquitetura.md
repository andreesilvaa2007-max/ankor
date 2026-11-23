# ADR-0064: Documentação geral e arquitetura

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 60d

## Contexto

A documentação cresceu sem uma organização definida. O Diátaxis separa a documentação em tutoriais, guias práticos, referência e explicação; o The Good Docs Project fornece templates Markdown para cada tipo; o arc42 é um template de documentação de arquitetura.

## Opções consideradas

- só organização Diátaxis
- Diátaxis + templates do The Good Docs Project
- arc42 completo para a arquitetura
- Diátaxis + Good Docs + arc42 reduzido
- **o anterior + diagramas em Mermaid**

## Decisão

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

## Justificação

Cada leitor encontra o tipo de documento de que precisa, e as frameworks usadas são reconhecidas. Diagramas em texto ficam versionados e podem ser revistos como código.

## Consequências

As pastas atuais de `docs/` têm de ser reorganizadas e as ligações atualizadas.
