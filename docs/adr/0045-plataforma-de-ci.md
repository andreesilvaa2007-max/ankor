# ADR-0045: Plataforma de CI

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 38a

## Contexto

É preciso uma plataforma de integração contínua. O repositório está no GitHub, que também fornece o Dependabot, as Releases e o registo de contentores usados noutras decisões.

## Opções consideradas

- GitHub Actions
- GitLab CI
- Jenkins
- CircleCI ou outras plataformas externas
- **GitHub Actions, com workflows que apenas chamam a harness**

## Decisão

GitHub Actions. Os workflows limitam-se a preparar o ambiente (checkout, uv, Docker) e a chamar comandos da harness; não contêm lógica de verificação própria.

## Justificação

Integração nativa com o resto do ecossistema GitHub. Como a lógica está na harness, a CI executa exatamente as mesmas verificações que se correm localmente, e mudar de plataforma exigiria apenas reescrever os invólucros.

## Consequências

Dependência do GitHub. Em repositórios privados, os minutos de CI são limitados.
