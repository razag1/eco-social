# Decisões aprovadas, hipóteses e pendências

## Decisões aprovadas em conversa

| ID | Decisão | Gate |
| --- | --- | --- |
| D-01 | Nome `Eco`; identidade clássica/minimalista, violeta | 00/04 |
| D-02 | Microblogging genérico, feed de pessoas seguidas | 00/01 |
| D-03 | Publicações apenas textuais na v1.0; avatar permanece obrigatório como recurso | 01/04 |
| D-04 | Extras: busca, bio, temas, responsividade, paginação, follow/unfollow, like/unlike | 00/01 |
| D-05 | Autor de post pode apagar comentário de terceiros, **não editar** | 01 |
| D-06 | Arquitetura monolito modular + React separado no mesmo monorepo | 02 |
| D-07 | Django/DRF, PostgreSQL, React/TS, testes, docs, CI/CD como stack prevista | 02 |
| D-08 | Seis entidades e política de exclusão definitiva, com perda de denúncias do conteúdo apagado | 03 |
| D-09 | Design violeta claro/escuro, mobile e desktop | 04 |
| D-10 | **Publicar abaixo da caixa de texto**, à direita | 04.2 |
| D-11 | Navegação mobile: Início, Busca, Perfil e Configurações | 04.6 |
| D-12 | WCAG 2.2 AA como meta adicional, não critério literal EBAC | 04.5 |
| D-13 | O responsável aprovou a matriz de compatibilidade em 28/12/2026 | 05.2 |
| D-14 | O responsável aprovou o encerramento do Gate 05 em 28/12/2026, considerando as ressalvas não impeditivas da auditoria | 05.10 |
| D-15 | TokenAuthentication nativo do DRF aprovado pelo responsável em 28/12/2026 conforme [ADR-004](../adr/ADR-004-auth-pendente.md) | 06.0 |

## Hospedagem e versionamento

Em **30/12/2026**, o responsável pelo Eco aprovou as decisões D-16 a D-21 para o planejamento do Gate 10. Os serviços de produção ainda não foram provisionados. O repositório GitHub já existe.

| ID | Decisão aprovada |
| --- | --- |
| D-16 | Orçamento de hospedagem estritamente limitado a **R$ 0**. |
| D-17 | Front-end React no Render Static Site Free. |
| D-18 | Back-end Django no Render Web Service Free. |
| D-19 | PostgreSQL no Neon Free. |
| D-20 | Avatares no Cloudinary Free, conforme a [ADR-005](../adr/ADR-005-media.md). |
| D-21 | GitHub gratuito para versionamento. |

Não contratar serviços pagos, permitir upgrades automáticos ou usar períodos de teste com cobrança posterior. Respeitar as cotas gratuitas e aceitar indisponibilidade temporária ao atingir os limites. Usar as URLs gratuitas dos serviços e manter os segredos de infraestrutura exclusivamente no servidor. O banco e os avatares devem ficar fora do disco efêmero do Render. Conferir as [condições de implantação](../operacao/ENTREGA_E_DEPLOY.md) antes do deploy.

## Pendências que bloqueiam partes do desenvolvimento

| ID | Questão | Gatilho/onde resolver |
| --- | --- | --- |
| P-01 | Inventário local [registrado](../qualidade/REGISTRO_DE_EVIDENCIAS.md#gate-0510) em 28/12/2026 | Resolvida na auditoria 05.10 |
| P-02 | [Matriz de compatibilidade aprovada](../qualidade/REGISTRO_DE_EVIDENCIAS.md#encerramento-formal-do-gate-05) | Resolvida em 28/12/2026 (D-13) |
| P-03 | Token nativo do DRF para a API. Armazenamento no React ainda sem decisão. | Mecanismo resolvido em 06.0 (D-15) |
| P-04 | Contrato final de URLs, payloads e status HTTP | Antes de implementar integração front/backend |
| P-05 | Render e Neon selecionados (D-17 a D-19). Provisionamento, integração e validação em produção pendentes | Verificar cotas e condições de custo zero antes do deploy e validar no Gate 10 |
| P-06 | Cloudinary Free selecionado (D-20). RF-04 usa mídia local no desenvolvimento. Provisionamento, integração e validação em produção pendentes | Conferir cotas antes do deploy e testar persistência, substituição e remoção no Gate 10 |
| P-07 | Critérios adicionais EBAC e prazo, caso a plataforma os disponibilize | Antes do Gate 12 |
| P-08 | Termos, aviso de privacidade, denúncia e retenção | Antes de abertura pública ampla |
| P-09 | Política de visibilidade de perfis/posts para não autenticados | Antes do contrato final de API |
| P-10 | Estabilizar política de mensagens da API e categorias de denúncias | Durante backend |
| P-11 | Política de backup/restauração/retention e arquivos órfãos de avatar | Antes de deploy |

## Inconsistências já corrigidas documentalmente

- `Post` não entra automaticamente no próprio feed; posts próprios são acessíveis no perfil, preservando a exigência 'apenas seguidos'.
- O enunciado fala em CRUD no objetivo; isso implica incluir editar/excluir, embora a lista resumida não detalhe as operações.
- A matriz de permissões é **cumulativa** (uma pessoa pode ser autor do post e do comentário).
- A política de denúncia implica perda de histórico após exclusão do alvo; consequência explicitada.
- A primeira migração deve conter `User` customizado se `AUTH_USER_MODEL` for adotado.
- A proposta de sessão foi substituída pela decisão D-15.
- O PDF de Continuous Delivery exemplifica o Bookstore e não determina uma hospedagem obrigatória para o Eco.
- Nenhum número de endpoints, limite de provedor, prazo ou link ainda não confirmado será apresentado como fato executado.
