# `AGENTS.md`

> **Estado:** especificação. O exemplo é ilustrativo.

## O que é

Instruções em Markdown lidas por agentes de IA (Codex, OpenCode, Cursor e, através do `CLAUDE.md`, Claude Code).

## Para que serve

Diz ao agente como o projeto funciona, que comandos usar, as convenções e quando uma tarefa está concluída.

## Exemplo

```markdown
<!-- harness:begin — gerado automaticamente, não editar à mão -->
# notas
## Comandos
- Verificar: `harness check` (`--fast` durante o trabalho, `--json` para erros estruturados)
- Tarefa concluída = `harness check` passa
## Regras
- Cobertura mínima: linhas 80%, ramos 70%
- Não enfraquecer nem apagar testes para os fazer passar
<!-- harness:end -->

## Notas do projeto
- (escritas pela equipa)
```

## Quem o edita

- **Depois de gerado:** Bloco gerado: harness (`harness regenerate`). Secção "Notas do projeto": equipa.
- **O agente do `harness task` pode alterá-lo?** Não.

## Ver também

- [ADR-0059](../../explicacao/adr/0059-conteudo-do-agents-md.md)
- [ADR-0023](../../explicacao/adr/0023-como-o-agente-conhece-e-usa-a-harness.md)
- [Especificação AGENTS.md](https://agents.md) (documentação oficial)
- [Visão geral dos ficheiros gerados](../projeto-gerado.md)
