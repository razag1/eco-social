# Guia de contribuição e revisão

Este documento descreve o processo **planejado** para a implementação do Eco. O repositório remoto ainda não foi criado neste pacote.

## Antes de qualquer alteração

1. Ler `PROJECT_CONTEXT.md`, `ROADMAP.md` e o requisito/fluxo afetado.
2. Verificar se a mudança é **EBAC obrigatória**, extra aprovado ou decisão técnica pendente.
3. Criar tarefa em `docs/planejamento/BACKLOG.md` caso ela não exista, com critérios claros.
4. Não alterar contratos HTTP, regras de exclusão ou permissões sem atualizar o documento responsável.

## Padrão de branches, commits e revisão (proposto)

- Branches descritivas `feat/`, `fix/`, `docs/`, `test/`.
- Escreva as mensagens de commit em português e siga Conventional Commits quando aplicável, como em `test: verifica a marca na tela inicial`.
- Pull requests pequenos, vinculados ao `BK-xxx` e ao `RF-xx`/`EB-xx` quando houver.
- Executar lint, testes automatizados e verificações de segurança pertinentes ao que foi alterado.
- Revisar alterações antes do merge em `main`; não incluir segredos nem material pessoal.

## Estrutura de um pull request

```markdown
## Objetivo
- BK-xxx: ...
## Requisitos atendidos
- RF-xx / EB-xx
## Implementação
- ...
## Testes executados
- Comando real: ...
- Resultado real: ...
## Riscos e pendências
- ...
## Documentos atualizados
- ...
```

## Convenções

- Documentação Markdown em português do Brasil.
- Código e API usam nomenclatura inglesa consistente.
- Tests/linters devem refletir as versões efetivamente definidas no Gate 05.
- Não incluir chamadas a APIs reais em documentação se os endpoints não existem.
- Para alteração de regra, atualizar `REGRAS_DE_NEGOCIO.md`, `API_REST.md`, `PLANO_DE_TESTES.md` e a matriz EBAC conforme impacto.
