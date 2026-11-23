# `.env`

> **Estado:** especificação. O exemplo é ilustrativo.

## O que é

Ficheiro opcional, criado pela pessoa, com variáveis secretas (por exemplo, o token do agente).

## Para que serve

Passa credenciais ao contentor sem as escrever no repositório.

## Exemplo

```sh
CLAUDE_CODE_OAUTH_TOKEN=…
```

## Quem o edita

- **Depois de gerado:** Pessoa.
- **O agente do `harness task` pode alterá-lo?** Não (leitura proibida).

## Notas

Está sempre no `.gitignore`; o gitleaks bloqueia commits com segredos. O nome exato da variável segue a documentação do agente.

## Ver também

- [ADR-0056](../../explicacao/adr/0056-credenciais-do-agente-no-contentor.md)
- [Visão geral dos ficheiros gerados](../projeto-gerado.md)
