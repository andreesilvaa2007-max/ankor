# `config/checkstyle.xml`

> **Estado:** especificação. O exemplo é ilustrativo.

## O que é

Regras de convenções de código do Checkstyle.

## Para que serve

Convenções da equipa (nomes, imports, tamanho de métodos); a formatação é do Spotless.

## Exemplo

```xml
<!-- Ponto de partida mínimo: ajustar às convenções da equipa. Sem regras de formatação. -->
<module name="Checker">
  <module name="TreeWalker">
    <module name="TypeName"/>
    <module name="MethodName"/>
    <module name="UnusedImports"/>
    <module name="MethodLength"><property name="max" value="60"/></module>
  </module>
</module>
```

## Quem o edita

- **Depois de gerado:** Equipa.
- **O agente do `harness task` pode alterá-lo?** Sim.

## Ver também

- [ADR-0041](../../explicacao/adr/0041-conflitos-entre-ferramentas-e-combinacoes-testadas.md)
- [Checkstyle configuration](https://checkstyle.org/config.html) (documentação oficial)
- [Visão geral dos ficheiros gerados](../projeto-gerado.md)
