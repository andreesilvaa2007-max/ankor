---
status: proposta
date: 2026-11-24
---

# ADR-0056: Credenciais do agente no contentor

## Contexto e problema

O contentor não tem o login do anfitrião; há login de subscrição, token de longa duração e chave de API.

## Fatores de decisão

* usar o plano sem custos extra
* não expor a configuração pessoal
* credenciais fora do Git

## Opções consideradas

* Montar `~/.claude`
* Chave de API
* Token da subscrição
* Login no contentor em volume próprio
* Login em volume + token + API documentada

## Resultado da decisão

Opção escolhida: «Login em volume + token + API documentada», porque usa o plano existente sem expor a configuração pessoal do anfitrião.

- **Por defeito:** login feito uma vez dentro do contentor com `harness agent login` (também proposto pelo `harness doctor --fix`). As credenciais ficam num volume Docker dedicado, persistente entre execuções.
- **Alternativa:** token de longa duração da subscrição numa variável de ambiente, passada pelo `compose.yaml` a partir do ambiente do anfitrião ou de um ficheiro `.env` incluído no `.gitignore`.
- **Documentado:** uso de chave de API.
- O adaptador do agente declara as formas de autenticação suportadas, e o `harness doctor` mostra qual está em uso.
- A pasta `~/.claude` do anfitrião nunca é montada.

**Justificação.** Usa o plano existente sem custos adicionais e não expõe ao contentor a configuração pessoal do anfitrião (histórico, memória, outros projetos). As credenciais ficam sempre fora do repositório, com o gitleaks como verificação.

### Consequências

* Bom, porque CI não precisa de credenciais
* Mau, porque passo manual na primeira utilização

A primeira utilização exige um passo manual. Quem tiver acesso ao token pode usar o plano associado. A CI não precisa de credenciais, porque os testes usam um agente simulado.

### Confirmação

`harness doctor` mostra a forma de autenticação ativa.

## Prós e contras das opções

### Montar `~/.claude`

* Bom, porque simples
* Mau, porque expõe histórico, memória e outros projetos

### Chave de API

* Bom, porque padrão de automação
* Mau, porque paga à parte

### Token da subscrição

* Bom, porque usa o plano, só o token entra
* Mau, porque token tem de ser guardado com cuidado

### Login no contentor em volume próprio

* Bom, porque nada pessoal entra
* Mau, porque passo manual inicial

### Login em volume + token + API documentada (escolhida)

* Bom, porque flexível e seguro por defeito
* Mau, porque três caminhos a documentar

## Mais informação

* Decisão n.º 48 do plano de decisões ([roadmap](../../roadmap.md)).
