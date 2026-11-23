# ADR-0061: Documentação dos ficheiros gerados

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 60a

## Contexto

A documentação da harness tem de descrever cada ficheiro que ela gera nos projetos. Segundo o Diátaxis, isto é documentação de referência, cuja estrutura deve seguir a do sistema descrito. Para formatos de configuração definidos pelo próprio projeto, uma prática comum é usar um JSON Schema como fonte única e gerar a referência a partir dele. O código-fonte gerado (exemplos Java) não é abrangido.

## Opções consideradas

- uma página de referência escrita à mão por ficheiro
- o anterior + comentário de cabeçalho em cada ficheiro gerado
- o anterior + JSON Schema para os formatos próprios, com referência gerada e autocompletar no editor
- o anterior + organização da documentação segundo o Diátaxis
- **o anterior + verificação na CI de que cada ficheiro está documentado**

## Decisão

- Cada ficheiro gerado tem uma página em `docs/referencia/ficheiros/`: o que é, para que serve, exemplo, quem o edita, se o agente o pode alterar e ligação à documentação oficial do formato.
- Os ficheiros gerados começam com um comentário que indica a versão da harness, o propósito e a página de referência, quando o formato aceita comentários.
- `.harness.yaml`, `pack.yaml` e `agents/*.yaml` têm um JSON Schema exportado dos modelos Pydantic; a referência desses formatos é gerada a partir do esquema, e os ficheiros incluem a linha `# yaml-language-server: $schema=…` para validação e autocompletar no editor.
- A documentação segue a organização Diátaxis ([ADR-0064](0064-documentacao-geral-e-arquitetura.md)).
- Um teste na CI falha se algum ficheiro de template não tiver página de referência ou se o esquema e a referência gerada estiverem desatualizados.

## Justificação

Quem abre um ficheiro gerado sabe o que é e onde ler mais. A referência dos formatos próprios não pode divergir do código. Não é possível acrescentar um ficheiro aos templates sem o documentar.

## Consequências

A build passa a gerar o esquema e a página de referência. É mais um teste para manter.
