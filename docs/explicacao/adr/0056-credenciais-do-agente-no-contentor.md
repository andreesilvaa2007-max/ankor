# ADR-0056: Credenciais do agente no contentor

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 48

## Contexto

O agente corre dentro do contentor, que não tem as credenciais do sistema de quem o usa. O Claude Code autentica-se com uma subscrição (usando os limites do plano) ou com uma chave de API (paga por utilização); para subscrições existe também um token de longa duração para ambientes automáticos.

## Opções consideradas

- montar a pasta `~/.claude` do sistema anfitrião no contentor
- chave de API numa variável de ambiente
- token de longa duração da subscrição numa variável de ambiente
- login feito uma vez dentro do contentor, guardado num volume Docker próprio
- **login em volume por defeito, token como alternativa e chave de API documentada**

## Decisão

- **Por defeito:** login feito uma vez dentro do contentor com `harness agent login` (também proposto pelo `harness doctor --fix`). As credenciais ficam num volume Docker dedicado, persistente entre execuções.
- **Alternativa:** token de longa duração da subscrição numa variável de ambiente, passada pelo `compose.yaml` a partir do ambiente do anfitrião ou de um ficheiro `.env` incluído no `.gitignore`.
- **Documentado:** uso de chave de API.
- O adaptador do agente declara as formas de autenticação suportadas, e o `harness doctor` mostra qual está em uso.
- A pasta `~/.claude` do anfitrião nunca é montada.

## Justificação

Usa o plano existente sem custos adicionais e não expõe ao contentor a configuração pessoal do anfitrião (histórico, memória, outros projetos). As credenciais ficam sempre fora do repositório, com o gitleaks como verificação.

## Consequências

A primeira utilização exige um passo manual. Quem tiver acesso ao token pode usar o plano associado. A CI não precisa de credenciais, porque os testes usam um agente simulado.
