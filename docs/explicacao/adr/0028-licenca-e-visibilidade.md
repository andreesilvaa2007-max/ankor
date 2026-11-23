# ADR-0028: Licença e visibilidade

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 26

## Contexto

Sem licença, um repositório público fica com "todos os direitos reservados": pode ser visto, mas não usado. A visibilidade (quem vê) e a licença (o que se pode fazer com o código) são decisões separadas. Outros grupos da mesma unidade curricular trabalham no mesmo enunciado até 4 de dezembro.

## Opções consideradas

Visibilidade:
- público com licença open source já
- **privado até à avaliação, com a licença já escolhida, e público depois**
- privado sempre, sem licença
- público sem licença
- privado e decidir no fim

Licença da harness:
- MIT
- BSD 3-Clause
- **Apache 2.0 + `NOTICE`**
- MIT + `CITATION.cff`

Licença dos projetos gerados:
- **`--license` com lista (MIT, Apache 2.0, GPL 3.0, nenhuma), por defeito nenhuma**
- a mesma lista com MIT por defeito
- a mesma lista com Apache 2.0 por defeito
- sem licença no projeto gerado

## Decisão

- O repositório fica **privado até à avaliação** e pode tornar-se público depois.
- A harness é distribuída sob **Apache License 2.0**, com um ficheiro [`NOTICE`](../../../NOTICE) de atribuição; `license = "Apache-2.0"` no `pyproject.toml`.
- `harness new --license mit|apache-2.0|gpl-3.0|none` define a licença do projeto gerado (por defeito `none`). A escolha é escrita em `LICENSE`, no bloco `<licenses>` do `pom.xml`, no `.harness.yaml` e no README.

## Justificação

Privado evita cópias durante o semestre; a entrega é por ZIP, por isso a visibilidade não afeta a avaliação. Público depois serve de portefólio.

A Apache 2.0 é open source e garante duas coisas pretendidas: a atribuição tem de se manter visível mesmo em versões alteradas (o `NOTICE` é obrigatório em redistribuições), e os nomes dos autores não podem ser usados para promover derivados (secção 6). É também a licença do Maven e do Maven Wrapper incluídos nos templates. Sendo permissiva, quem usa a harness pode alterar livremente os ficheiros gerados.

Nos projetos gerados não se impõe uma licença sem perguntar.

## Consequências

- Só o dono do repositório pode mudar a visibilidade.
- Num repositório privado, a proteção de branches exige GitHub Pro do dono, e os minutos de CI são limitados.
- A Apache 2.0 exige assinalar alterações em ficheiros modificados por terceiros.
