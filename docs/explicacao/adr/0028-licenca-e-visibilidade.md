---
status: proposta
date: 2026-11-24
---

# ADR-0028: Licença e visibilidade

## Contexto e problema

Sem licença, um repositório público fica com todos os direitos reservados. Visibilidade e licença são decisões distintas; outros grupos fazem o mesmo enunciado.

## Fatores de decisão

* evitar cópias durante o semestre
* atribuição de autoria visível
* nomes dos autores não usados para promoção
* portefólio depois

## Opções consideradas

* Público + open source já
* Privado até à avaliação, público depois, licença já escolhida
* Licença MIT
* Licença BSD 3-Clause
* Licença Apache 2.0 + NOTICE
* Projetos gerados: `--license`, por defeito nenhuma

## Resultado da decisão

Opções escolhidas: «Privado até à avaliação, público depois, licença já escolhida», «Licença Apache 2.0 + NOTICE», «Projetos gerados: `--license`, por defeito nenhuma», porque cumpre os dois requisitos de autoria e mantém o projeto open source, protegido até à nota.

- O repositório fica **privado até à avaliação** e pode tornar-se público depois.
- A harness é distribuída sob **Apache License 2.0**, com um ficheiro [`NOTICE`](../../../NOTICE) de atribuição; `license = "Apache-2.0"` no `pyproject.toml`.
- `harness new --license mit|apache-2.0|gpl-3.0|none` define a licença do projeto gerado (por defeito `none`). A escolha é escrita em `LICENSE`, no bloco `<licenses>` do `pom.xml`, no `.harness.yaml` e no README.

**Justificação.** Privado evita cópias durante o semestre; a entrega é por ZIP, por isso a visibilidade não afeta a avaliação. Público depois serve de portefólio.

A Apache 2.0 é open source e garante duas coisas pretendidas: a atribuição tem de se manter visível mesmo em versões alteradas (o `NOTICE` é obrigatório em redistribuições), e os nomes dos autores não podem ser usados para promover derivados (secção 6). É também a licença do Maven e do Maven Wrapper incluídos nos templates. Sendo permissiva, quem usa a harness pode alterar livremente os ficheiros gerados.

Nos projetos gerados não se impõe uma licença sem perguntar.

### Consequências

* Bom, porque utilizadores podem alterar livremente os ficheiros gerados
* Mau, porque só o dono pode mudar a visibilidade

- Só o dono do repositório pode mudar a visibilidade.
- Num repositório privado, a proteção de branches exige GitHub Pro do dono, e os minutos de CI são limitados.
- A Apache 2.0 exige assinalar alterações em ficheiros modificados por terceiros.

### Confirmação

`LICENSE` e `NOTICE` na raiz; `license = "Apache-2.0"` no `pyproject.toml`.

## Prós e contras das opções

### Público + open source já

* Bom, porque portefólio imediato
* Mau, porque risco de plágio

### Privado até à avaliação, público depois, licença já escolhida (escolhida)

* Bom, porque protege o trabalho e prepara o portefólio
* Mau, porque proteção de branches e minutos de CI limitados em privado

### Licença MIT

* Bom, porque curta e conhecida
* Mau, porque atribuição só no código

### Licença BSD 3-Clause

* Bom, porque protege os nomes
* Mau, porque atribuição só no código

### Licença Apache 2.0 + NOTICE (escolhida)

* Bom, porque atribuição obrigatória em derivados; proíbe uso dos nomes; padrão no ecossistema Java
* Mau, porque mais longa de explicar

### Projetos gerados: `--license`, por defeito nenhuma (escolhida)

* Bom, porque não impõe licença sem perguntar
* Mau, porque mais templates

## Mais informação

* Decisão n.º 26 do plano de decisões ([roadmap](../../roadmap.md)).
