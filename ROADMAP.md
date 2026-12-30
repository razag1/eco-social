# Roadmap — Eco v1.0 (sem datas inventadas)

Em 28/12/2026, o responsável pelo projeto aprovou a matriz de compatibilidade de 05.2 e o encerramento do Gate 05, considerando as ressalvas não impeditivas da auditoria 05.10.

| Gate | Resultado esperado | Estado | Critério de saída |
| --- | --- | --- | --- |
| 00 — Produto e escopo | Nome, posicionamento e extras | **Aprovado** | Escopo explícito |
| 01 — Requisitos e regras | Regras do negócio e limites | **Aprovado** | Requisitos rastreáveis ao enunciado |
| 02 — Arquitetura | Monolito modular + REST + React | **Aprovado** | Responsabilidades e decisões documentadas |
| 03 — Dados | ER, constraints, políticas de exclusão | **Aprovado** | Modelagem coerente e validável |
| 04 — Interface | Identidade, wireframes, acessibilidade | **Aprovado** | Fluxos essenciais especificados |
| 05 — Ambiente | Repositório e projetos iniciais verificáveis | **Concluído e aprovado** | Auditoria Windows, dependências e smoke tests locais |
| 06 — Back-end | API Django funcional e testada | Em andamento (Lotes A e B testados localmente) | Fluxos críticos REST e permissões passando |
| 07 — Front-end | Interface React funcional | Pendente | Telas principais e estados implementados |
| 08 — Integração | Fluxos ponta a ponta | Pendente | Cadastro → follow → post → like/comment → perfil |
| 09 — Qualidade/segurança | Testes e auditoria de acesso | Pendente | Sem violações críticas; evidências registradas |
| 10 — Deploy | App público e persistente | Pendente. Fornecedores escolhidos, serviços de produção ainda não provisionados | Custo de R$ 0, URL gratuita funcional, dados e avatares persistentes, HTTPS |
| 11 — Documentação | README operacional e API | Pendente | Terceiro consegue instalar/usar com instruções reais |
| 12 — Entrega EBAC | Revisão final e publicação | Pendente | Matriz obrigatória comprovada + links GitHub/deploy |

## Gate 05 — preparação, execução incremental

| ID | Ação | Evidência de conclusão |
| --- | --- | --- |
| 05.1 | Auditoriar Windows, Python, Poetry, Node/npm, Git, VS Code, Docker/Compose/WSL e `psql` | Saída de versões coletada e analisada |
| 05.2 | Selecionar versões coerentes com o ambiente e documentar | [Matriz aprovada pelo responsável em 28/12/2026](docs/qualidade/REGISTRO_DE_EVIDENCIAS.md#encerramento-formal-do-gate-05) |
| 05.3 | Criar estrutura real do monorepo | Diretórios existentes e identificados |
| 05.4 | Configurar Git, README, `.gitignore`, GitHub | Repositório verificável, sem segredos |
| 05.5 | Preparar Python, Poetry, ambiente virtual | Resolução de dependências demonstrada |
| 05.6 | Iniciar Django + DRF + modelo customizado `User` | `manage.py check` e primeira migração testados |
| 05.7 | Preparar PostgreSQL e Docker/Compose, se viáveis | Conexão e migrações reproduzíveis |
| 05.8 | Iniciar React + TS | Validada localmente. Servidor e build funcionando. Veja o [registro de 05.8](docs/qualidade/REGISTRO_DE_EVIDENCIAS.md#gate-058). |
| 05.9 | Configurar lint, formatador e testes mínimos | [Validada localmente](docs/qualidade/REGISTRO_DE_EVIDENCIAS.md#gate-059) com 12 testes Django e 2 Vitest. Reconfirmada em 05.10. |
| 05.10 | Auditoria de abertura do desenvolvimento | Checklist e evidências de saída completos |

**Auditoria 05.10.** O [checklist e a matriz](docs/qualidade/REGISTRO_DE_EVIDENCIAS.md#gate-0510) preservam o parecer técnico com ressalvas. A pendência P-03 foi resolvida em 06.0.

## Gate 06 — Back-end

| Etapa | Estado |
| --- | --- |
| 06.0 — BK-006 | [Token nativo do DRF](docs/adr/ADR-004-auth-pendente.md) aprovado pelo responsável em 28/12/2026 |
| 06.1 — BK-007 | [Cadastro, login, logout e consulta do titular](docs/arquitetura/API_REST.md) implementados e [testados no PostgreSQL](docs/qualidade/REGISTRO_DE_EVIDENCIAS.md#gate-061) |
| 06.2 — BK-008 | [Troca independente de senha](docs/arquitetura/API_REST.md#troca-de-senha) implementada com revogação e novo login obrigatório. [TC-05 validado na API local](docs/qualidade/REGISTRO_DE_EVIDENCIAS.md#gate-062). |
| Lote A — BK-009 e BK-010 | [Perfil e foto](docs/arquitetura/API_REST.md#perfil-e-foto) testados com as correções de 06.2 no PostgreSQL. [Evidências locais](docs/qualidade/REGISTRO_DE_EVIDENCIAS.md#lote-a). Interface e persistência no deploy pendentes. |
| Lote B — BK-011 a BK-017 | [API social](docs/arquitetura/API_REST.md#lote-b) com relacionamentos, CRUD textual, curtidas, comentários e feed exclusivo. [Evidências locais](docs/qualidade/REGISTRO_DE_EVIDENCIAS.md#lote-b). Interface, integração no navegador e deploy pendentes. |

## Sequência recomendada após ambiente

1. **Identidade e dados:** `accounts.User` customizado ANTES da primeira migração; constraints e relacionamentos.
2. **Autenticação:** cadastro, login, token nativo do DRF, logout, alteração de senha; permissões básicas.
3. **Relacionamentos:** follow/unfollow, listagens e bloqueio de autorrelacionamento.
4. **Publicações:** CRUD textual, validações e ownership.
5. **Interações:** likes, comentários, autor da publicação pode apagar comentários.
6. **Feed:** filtragem exclusivamente por seguidos, ordem e cursor.
7. **Perfil e avatar:** edição parcial de nome/foto/senha, biografia.
8. **Extras finais:** busca, temas, relatórios e moderação básica, exclusão de conta.
9. **Integração, E2E, segurança, deploy e documentação de execução**, nesta ordem dependente de evidências.

## Gate 10 — planejamento de hospedagem

Em 30/12/2026, o responsável aprovou [D-16 a D-21](docs/planejamento/DECISOES_E_PENDENCIAS.md#hospedagem-e-versionamento). O plano prevê Render Static Site Free para React, Render Web Service Free para Django, Neon Free para PostgreSQL, Cloudinary Free para avatares e GitHub gratuito para versionamento.

P-05 e P-06 seguem abertas para integração e validação em produção. Antes do deploy, verificar as cotas e condições vigentes segundo o [checklist de implantação](docs/operacao/ENTREGA_E_DEPLOY.md#checklist-de-deploy). Se a operação puder gerar cobrança, manter o Gate 10 pendente.

## Protocolo de conclusão de tarefa

- Critérios de aceitação escritos antes da implementação.
- Backend verifica permissões, dados e integridade; UI não é controle de segurança.
- Teste automatizado onde aplicável, incluindo casos de falha.
- Atualização do contrato de API e documentação, se houve alteração.
- Resultado real registrado (comando, ambiente, data e evidência), sem marcar "aprovado" antecipadamente.
- Reavaliação da matriz EBAC a cada Gate.

Backlog detalhado: [docs/planejamento/BACKLOG.md](docs/planejamento/BACKLOG.md).
