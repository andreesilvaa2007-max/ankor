# ADR-0033: Framework e bibliotecas de teste Java

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 30

## Contexto

Os projetos Java gerados precisam de uma framework de testes e, opcionalmente, de bibliotecas de *assertions* e de *mocks*.

## Opções consideradas

- só JUnit 5
- JUnit 5 + AssertJ
- JUnit 5 + AssertJ + Mockito
- JUnit 5 + testes parametrizados
- **JUnit 5 + testes parametrizados + AssertJ; Mockito só quando for preciso**

## Decisão

O template inclui JUnit 5 (Jupiter), o módulo `junit-jupiter-params` e AssertJ. O teste de exemplo usa `@ParameterizedTest` e `assertThat(...)`. O Mockito não é incluído por defeito; o `AGENTS.md` indica que deve ser acrescentado quando for preciso simular dependências.

## Justificação

O JUnit 5 é o padrão em Java. Os testes parametrizados cobrem muitos casos com pouco código. O AssertJ torna os testes legíveis e as falhas fáceis de perceber, para pessoas e para agentes. Não se incluem dependências sem uso.

## Consequências

Duas APIs a conhecer além do JUnit básico.
