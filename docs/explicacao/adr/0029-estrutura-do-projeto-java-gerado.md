# ADR-0029: Estrutura do projeto Java gerado

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 27

## Contexto

O projeto Java gerado precisa de código de exemplo: o `harness check` final ([ADR-0016](0016-passos-do-harness-new.md)) e a análise estática precisam de algo real para verificar. Em Java, a estrutura de pastas tem de corresponder ao pacote, e mudar de pacote mais tarde obriga a mover pastas.

## Opções consideradas

- só `Main.java` e um teste
- exemplo pequeno com a lógica separada do `main`
- o anterior + opção `--package`
- **o anterior + `--describe` substitui o exemplo**
- o anterior + comando `harness run`

## Decisão

```
src/main/java/<pacote>/
├── Main.java          # só lê argumentos e imprime
└── Calculadora.java   # a lógica (ex.: média), testável
src/test/java/<pacote>/
└── CalculadoraTest.java
```

- `harness new … --package <pacote>`; se faltar, pergunta, com valor por defeito derivado do nome do projeto. O `groupId`/`artifactId` do `pom.xml` seguem o pacote e o nome.
- Com `--describe`, o pedido ao agente inclui criar o código do domínio pedido e apagar o exemplo.

## Justificação

Separar a entrada/saída da lógica é o desenho testável recomendado: há casos reais para testar e para a análise estática. O pacote correto desde o início evita renomeações. O código de exemplo não fica no projeto quando o agente cria o domínio.

## Consequências

O pedido gerado pelo `harness task` para o `--describe` tem de incluir a instrução de apagar o exemplo. Um comando `harness run` é tratado noutra decisão (comandos extra).
