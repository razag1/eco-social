# Requisitos — IDs estáveis

## Funcionais obrigatórios relacionados ao enunciado

| ID | Requisito | Fonte EBAC | Critério de aceitação planejado |
| --- | --- | --- | --- |
| RF-01 | Criar conta | EB-01 | Dados válidos criam conta; duplicidades rejeitadas |
| RF-02 | Autenticar e encerrar sessão | EB-01 | Credenciais válidas permitem acesso; logout invalida acesso |
| RF-03 | Alterar nome individualmente | EB-02 | Não exige alterar foto/senha |
| RF-04 | Alterar foto individualmente | EB-02 | Não exige alterar nome/senha; avatar novo exibido |
| RF-05 | Alterar senha individualmente | EB-02 | Requer validação segura; não exige alterar nome/foto |
| RF-06 | Seguir usuários | EB-03 | Relacionamento único, sem seguir a si próprio |
| RF-07 | Listar seguidores e seguidos | EB-03 | Listas corretas e navegáveis |
| RF-08 | Exibir feed somente de seguidos | EB-04 | Nenhum post de não seguido ou próprio aparece por inclusão automática |
| RF-09 | Criar publicação | EB-05 | Texto válido persistido e associado ao autor |
| RF-10 | Visualizar publicação | EB-05 | Conteúdo disponível em perfil/detalhe e feed autorizado |
| RF-11 | Editar publicação própria | EB-05 | Somente autor altera; registro indica edição |
| RF-12 | Excluir publicação própria | EB-05 | Somente autor/moderador apaga; dependências tratadas |
| RF-13 | Curtir publicação | EB-06 | Um like por usuário/post; contagem correta |
| RF-14 | Comentar publicação | EB-06 | Comentário associado ao post e autor |

## Funcionais adicionais aprovados

| ID | Requisito | Critério de aceitação planejado |
| --- | --- | --- |
| RF-15 | Deixar de seguir | Relação removida e feed atualizado |
| RF-16 | Descurtir | Like removido; não duplica |
| RF-17 | Buscar usuários | Pesquisa por nome/username sem distinção de caixa |
| RF-18 | Biografia | Edição facultativa até 160 caracteres |
| RF-19 | Paginar feed | Até 20 posts por página, sem repetição de registros |
| RF-20 | Temas claro, escuro e automático | Preferência aplicada e persistida no navegador |
| RF-21 | Interface responsiva | Fluxos essenciais operáveis em mobile/desktop |
| RF-22 | Editar/excluir comentário próprio | Autor pode editar e remover o próprio comentário |
| RF-23 | Dono da publicação exclui comentário | Dono pode apagar qualquer comentário de sua publicação, nunca editar o de terceiros |
| RF-24 | Denunciar publicação/comentário | Registro válido e revisável no Django Admin |
| RF-25 | Excluir conta própria | Operação autenticada com confirmação e limpeza conforme política |
| RF-26 | Administração/moderação | Acesso restrito a pessoas autorizadas |

## Técnicos e de entrega

| ID | Requisito | Fonte / natureza |
| --- | --- | --- |
| RT-01 | Python com Django | Obrigatório EBAC |
| RT-02 | API REST | Obrigatório EBAC |
| RT-03 | Banco de dados | Obrigatório EBAC; PostgreSQL é escolha nossa |
| RT-04 | Front-end funcional | Obrigatório EBAC; React é opção permitida |
| RT-05 | Deploy acessível publicamente | Obrigatório EBAC |
| RT-06 | Código via GitHub | Obrigatório EBAC |
| RT-07 | README com uso e URL de deploy | Obrigatório EBAC |
| RT-08 | Testes automatizados, CI/CD, OpenAPI | Melhoria técnica aprovada |
| RT-09 | WCAG 2.2 AA como meta | Melhoria de qualidade aprovada |

### Regra de prioridade

**Obrigatórios EBAC primeiro.** Extras não podem impedir a entrega. Contratos completos em documentos especializados; especificações ainda não implementadas.
