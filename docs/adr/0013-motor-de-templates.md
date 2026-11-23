# ADR-0013: Motor de templates

- **Estado:** Proposta
- **Data:** 2026-11-23
- **Decisão do plano:** 11b

## Contexto

É preciso decidir: motor de templates.

## Opções consideradas

- `str.replace`
- `string.Template`
- Jinja2 em tudo
- copier como biblioteca
- **Jinja2 só em `*.j2`**

## Decisão

Jinja2 apenas nos ficheiros `*.j2` (a extensão é removida no destino); os outros são copiados tal e qual.

## Justificação

Jinja2 é o padrão (Ansible, cookiecutter, copier). O `.j2` evita o choque com o `${{ }}` do GitHub Actions e mostra logo que ficheiros têm variáveis. O copier faria "o trabalho por nós".

## Consequências

—
