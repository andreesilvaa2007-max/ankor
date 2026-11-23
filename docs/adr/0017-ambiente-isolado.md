# ADR-0017: Ambiente isolado

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 15

## Contexto

É preciso decidir: ambiente isolado.

## Opções consideradas

- Docker
- Podman
- VM (Vagrant)
- Nix
- **Docker + devcontainer**
- (variante) devcontainer para o humano + sandbox endurecida para o agente

## Decisão

Docker + devcontainer, usado pelo humano e pelo agente.

## Justificação

O mesmo ambiente no terminal, no editor, na CI e para o agente. Funciona no VS Code, no JetBrains e no Codespaces. Num projeto académico, a conveniência compensa.

## Consequências

O devcontainer partilha a pasta e as credenciais Git com o host, e os contentores partilham o kernel. O agente não está fortemente isolado. Num projeto real: contentor endurecido (sem credenciais, rede limitada, sem root) ou VM.
