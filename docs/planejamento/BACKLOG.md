# Backlog de implementação — tarefas rastreáveis

BK-003 e BK-004 verificados no Windows. A [execução de BK-005](../qualidade/REGISTRO_DE_EVIDENCIAS.md) confirmou a primeira migração, as constraints e a autenticação nativa por username. A validação funcional no admin continua pendente.

BK-006 resolvido pela [ADR-004](../adr/ADR-004-auth-pendente.md). BK-007 implementado e testado localmente com GET do titular. BK-008 [testado em 06.2](../qualidade/REGISTRO_DE_EVIDENCIAS.md#gate-062). BK-009 e BK-010 testados na API no [Lote A](../qualidade/REGISTRO_DE_EVIDENCIAS.md#lote-a). A persistência da foto foi verificada localmente. Falta validá-la no deploy.

BK-011 a BK-017 implementados e [testados no PostgreSQL no Lote B](../qualidade/REGISTRO_DE_EVIDENCIAS.md#lote-b). BK-029 tem cobertura local para contas e API social. A jornada React de BK-030 permanece pendente. A permissão de excluir conteúdo não implementa o fluxo de denúncias de BK-027.

## Prioridade

`P0`: necessário para TCC EBAC; `P1`: melhoria aprovada importante; `P2`: acabamento/operacional. **A ordem respeita dependências e não implica duração.**

| ID | Prioridade | Entrega concreta | Dependência | Referência | Critério de aceite básico |
| --- | --- | --- | --- | --- | --- |
| BK-001 | P0 | Auditoria Windows: versões/compatibilidade | — | Gate 05.1 | Diagnóstico real registrado |
| BK-002 | P0 | Stack fixada, monorepo e Git inicializados | BK-001 | Gate 05.2–05.4 | Pastas reais e versionadas, sem segredos |
| BK-003 | P0 | Backend Django + Poetry + DRF inicial | BK-002 | RT-01/02 | `manage.py check` executado |
| BK-004 | P0 | PostgreSQL + migrações | BK-003/005 | EB-10 | DB conecta, migrações aplicam |
| BK-005 | P0 | `User` customizado e constraints | BK-003, antes da 1ª migração | RF-01/03 | `AUTH_USER_MODEL` coerente e testes de unicidade |
| BK-006 | P0 | Definir estratégia de autenticação | BK-002 | P-03 | ADR-004 encerrado e contrato documentado |
| BK-007 | P0 | Cadastro/login/logout API | BK-004/005/006 | RF-01/02 | TC-01/02 passam |
| BK-008 | P0 | Alteração de senha isolada | BK-007 | RF-05 | TC-05 passa |
| BK-009 | P0 | Editar nome e biografia parcialmente | BK-005/007 | RF-03/18 | TC-03 passa |
| BK-010 | P0 | Upload/remover foto com storage | BK-005/007 | RF-04 | TC-04 passa e persistência comprovada |
| BK-011 | P0 | Model `Follow` e constraints | BK-005 | RF-06/07 | autorrelacionamento/duplicata bloqueados |
| BK-012 | P0 | API follow/unfollow e listas | BK-011/007 | RF-06/07/15 | TC-06/07 passam |
| BK-013 | P0 | Model `Post` e CRUD REST | BK-005/007 | RF-09/12 | TC-10/11/12 passam |
| BK-014 | P0 | Model `Like` e endpoints | BK-013 | RF-13/16 | TC-13 passa |
| BK-015 | P0 | Model `Comment` e endpoints | BK-013 | RF-14/22 | TC-14 passa |
| BK-016 | P0 | Regra do autor do post excluir comentário alheio | BK-015 | RF-23 | TC-15 passa; edição negada |
| BK-017 | P0 | Feed exclusivo, ordenação, cursor | BK-012/013 | RF-08/19 | TC-08/09 passam |
| BK-018 | P0 | React/TS inicial e navegação | BK-002 | RT-04 | App executa/build real |
| BK-019 | P0 | Telas cadastro/login e sessão | BK-007/018 | UI-01/02 | Fluxo E2E funcional |
| BK-020 | P0 | Feed/composer abaixo do texto | BK-013/017/018 | UI-03/04 | Publica, mostra lista correta |
| BK-021 | P0 | Detalhe/likes/comentários e permissões | BK-014/016/018 | UI-05 | E2E de interação e deleção passa |
| BK-022 | P0 | Perfis, avatar, edição independente de nome/senha | BK-008/009/010/018 | UI-06/07/08 | TC-03/04/05 via UI |
| BK-023 | P0 | Seguidores/seguidos e follow UI | BK-012/018 | UI-09 | Navegação/listas funcionam |
| BK-024 | P1 | Busca de usuários | BK-005/018 | RF-17/UI-10 | Busca name/username e estado vazio |
| BK-025 | P1 | Tema claro/escuro/auto | BK-018 | RF-20/UI-11 | Preferência persistida; legibilidade |
| BK-026 | P1 | Responsividade e navegação acessível | BK-018/019/020/021/022 | RF-21 | Teste mobile + teclado |
| BK-027 | P1 | `Report` e moderação básica | BK-013/015 | RF-24/26 | Alvo XOR e revisão no admin |
| BK-028 | P1 | Exclusão de conta e limpeza | BK-022/027 | RF-25 | Exclusão validada e dependências tratadas |
| BK-029 | P0 | Testes integração API e modelo | BK-007..017 | EB-01..06, EB-09/10 | TC-01..17 e erros relevantes |
| BK-030 | P0 | Testes E2E jornada principal | BK-019..023 | EB-01..06, EB-11 | Fluxos públicos e autenticados passam |
| BK-031 | P1 | Auditoria acessibilidade/segurança | BK-024..030 | RT-09 | TC-19..24, achados corrigidos |
| BK-032 | P0 | Deploy online e storage persistente | BK-029/030 | EB-07 | TC-25 passa em rede externa |
| BK-033 | P0 | README operacional e OpenAPI real | BK-030/032 | EB-08 | Passos testados; URLs existentes |
| BK-034 | P0 | Auditoria final EBAC / matriz | BK-031/032/033 | EB-01..11 | Evidências em todos requisitos |
| BK-035 | P0 | Entrega formal do TCC | BK-034 | Gate 12 | URL deploy + GitHub enviados conforme plataforma |

## Detalhe de tarefas críticas

### BK-005 — User customizado (antes da primeira migração)

- Definir `AbstractUser` com `username`/`email` case-insensitive e dados de perfil.
- Configurar `AUTH_USER_MODEL` na fase inicial.
- Verificar migração `0001_initial`, constraints, login e admin.
- Testar cadastro duplicado, incluindo variação de maiúsculas/minúsculas.

### BK-016 — permissão especial de comentário

- Cobrir três caminhos positivos: autor do comentário, autor do post, moderador autorizado.
- Cobrir dois negativos: terceiro autenticado sem papel e anônimo.
- Garantir que **editar comentário de terceiro é negado ao autor da publicação**.
- Atualizar contador de comentários após exclusão.

### BK-017 — feed

- Consulta baseada **somente em follows**, não popularidade.
- Ordem `created_at DESC, id DESC`, cursores e página máxima 20.
- Teste com três pessoas, empates de horário, nova publicação e unfollow.
- Post próprio somente no perfil, salvo relação que não pode existir consigo próprio.

### BK-032 — deploy

- Selecionar fornecedores após verificar franquias e custos atuais.
- Banco e avatar devem persistir após reinicialização de serviços.
- Testar HTTPS/CSRF/CORS, migrações, sem dados sensíveis em logs.

**Regra de avanço:** não começar um item dependente de decisão pendente sem registrá-la primeiro em `DECISOES_E_PENDENCIAS.md`.
