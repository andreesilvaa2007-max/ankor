# ADR-0050: Verificações do harness doctor

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 42

## Contexto

O `harness doctor` é o mecanismo de diagnóstico: identifica o que impede a harness ou o projeto de funcionar e indica como corrigir. A harness é utilizável sem agente de IA (criação e verificação de projetos), mas `harness task` e `harness new --describe` precisam de um.

## Opções consideradas

- só ferramentas do sistema
- sistema, projeto e Git
- todos os grupos (sistema, projeto, Git, agente, recursos)
- o anterior + `--fix`
- **todos os grupos + verificações declaradas por pack + `--json`**

## Decisão

| Grupo | Verificações |
|---|---|
| Sistema | Docker instalado e a correr, `docker compose`, git, uv, `gh` (se usado) |
| Projeto | `.harness.yaml` válido, pack existente, versão da harness, imagem construída |
| Git | repositório, hooks instalados, remoto, alterações pendentes |
| Agente | agente instalado no contentor e com sessão iniciada |
| Recursos | espaço em disco, memória disponível para o Docker |

- Cada falha mostra a correção sugerida.
- Cada pack pode declarar verificações próprias no `pack.yaml`.
- `--json` devolve o resultado estruturado.
- A falta de agente é um **aviso**, não uma falha: "agente não disponível — `harness task` e `harness new --describe` não podem ser usados". O `harness task` mostra a mesma mensagem e termina sem efeitos.
- `--fix`, aplicando apenas correções seguras e não destrutivas, é uma extensão opcional.

## Justificação

Diagnóstico completo e extensível pela mesma via que o resto da harness (configuração dos packs). A saída estruturada permite a um agente diagnosticar o ambiente. Tratar o agente como opcional permite usar a harness sem conta num serviço de IA.

## Consequências

Mais verificações para implementar e testar e mais um campo no `pack.yaml`.
