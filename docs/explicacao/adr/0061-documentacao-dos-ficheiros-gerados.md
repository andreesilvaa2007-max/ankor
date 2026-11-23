---
status: proposta
date: 2026-11-24
---

# ADR-0061: Documentação dos ficheiros gerados

## Contexto e problema

A documentação da harness tem de descrever cada ficheiro gerado. Diátaxis classifica isto como referência; para formatos próprios, o padrão é JSON Schema como fonte única com referência gerada.

## Fatores de decisão

* nunca desatualizada
* útil a quem abre o ficheiro
* impossível esquecer

## Opções consideradas

* Página à mão por ficheiro
* + comentário de cabeçalho
* + JSON Schema dos formatos próprios
* + Diátaxis
* + verificação na CI

## Resultado da decisão

Opção escolhida: «+ verificação na CI», porque combina referência completa, fonte única para os formatos próprios e verificação automática.

- Cada ficheiro gerado tem uma página em `docs/referencia/ficheiros/`: o que é, para que serve, exemplo, quem o edita, se o agente o pode alterar e ligação à documentação oficial do formato.
- Os ficheiros gerados começam com um comentário que indica a versão da harness, o propósito e a página de referência, quando o formato aceita comentários.
- `.harness.yaml`, `pack.yaml` e `agents/*.yaml` têm um JSON Schema exportado dos modelos Pydantic; a referência desses formatos é gerada a partir do esquema, e os ficheiros incluem a linha `# yaml-language-server: $schema=…` para validação e autocompletar no editor.
- A documentação segue a organização Diátaxis ([ADR-0064](0064-documentacao-geral-e-arquitetura.md)).
- Um teste na CI falha se algum ficheiro de template não tiver página de referência ou se o esquema e a referência gerada estiverem desatualizados.

**Justificação.** Quem abre um ficheiro gerado sabe o que é e onde ler mais. A referência dos formatos próprios não pode divergir do código. Não é possível acrescentar um ficheiro aos templates sem o documentar.

### Consequências

* Bom, porque modeline `yaml-language-server`

A build passa a gerar o esquema e a página de referência. É mais um teste para manter.

### Confirmação

Teste na CI compara ficheiros de template com páginas de referência.

## Prós e contras das opções

### Página à mão por ficheiro

* Bom, porque simples e completa
* Mau, porque desatualiza

### + comentário de cabeçalho

* Bom, porque contexto no próprio ficheiro
* Mau, porque JSON estrito sem comentários

### + JSON Schema dos formatos próprios

* Bom, porque nunca desatualizada; autocompletar
* Mau, porque passo de geração

### + Diátaxis

* Bom, porque framework reconhecida
* Mau, porque reorganizar `docs/`

### + verificação na CI (escolhida)

* Bom, porque impossível acrescentar ficheiro sem documentar
* Mau, porque mais um teste

## Mais informação

* Decisão n.º 60a do plano de decisões ([roadmap](../../roadmap.md)).
