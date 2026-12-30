# API REST — Eco v1

A base é `/api/v1/`. A API local implementa oito operações de contas e 16 operações sociais. As rotas candidatas estão identificadas separadamente.

## Convenções

- Respostas JSON para operações comuns; `multipart/form-data` apenas para avatar.
- HTTPS em produção; nunca devolver senha/hash, cookies sensíveis ou campos internos do Django.
- Erros previsíveis, com status HTTP apropriado; mensagens úteis sem revelar existência de contas no login.
- Nas rotas sociais, use o id numérico do usuário, post ou comentário indicado no caminho. O perfil público por username continua proposto.
- Datas em ISO 8601 com fuso/UTC; o front-end formata para pt-BR.
- A [ADR-004](../adr/ADR-004-auth-pendente.md) define o token nativo do DRF. Envie JSON com `Content-Type: application/json`. Use HTTPS em produção.

## Contrato implementado no Lote A

| Método e caminho completo | Entrada | Sucesso |
| --- | --- | --- |
| POST /api/v1/auth/register/ | JSON com username, email, display_name e password obrigatórios | 201 com o próprio perfil, sem emissão de token |
| POST /api/v1/auth/login/ | JSON com identifier (username ou e-mail) e password | 200 com `{"token":"<chave>"}` |
| GET /api/v1/users/me/ | Token obrigatório, sem corpo | 200 com o próprio perfil |
| PATCH /api/v1/users/me/ | Token e JSON com display_name e/ou bio | 200 com o perfil atualizado |
| PATCH /api/v1/users/me/avatar/ | Token e multipart/form-data com um arquivo avatar | 200 com o perfil atualizado |
| DELETE /api/v1/users/me/avatar/ | Token, sem corpo | 204 mesmo se já não havia foto |
| POST /api/v1/auth/logout/ | Token obrigatório, sem corpo | 204 sem conteúdo. Revoga a chave compartilhada. |
| POST /api/v1/auth/change-password/ | Token e três campos de senha obrigatórios | 204 sem corpo. Exige novo login. |

Cadastro e login dispensam autorização. Omita a credencial anterior nesses pedidos. Para todas as operações protegidas use `Authorization: Token <chave>`. Sessão e Bearer não autenticam. O login reutiliza a chave ativa. Depois do logout, um novo login emite outra chave.

Exemplo de cadastro com valores ilustrativos. Substitua o marcador de senha no cliente.

```json
{"username":"Eco_01","email":"Pessoa@example.com","display_name":"Pessoa","password":"<senha>"}
```

O login aceita `{"identifier":"eco_01","password":"<senha>"}` ou o e-mail no mesmo campo. A senha preserva espaços. Os identificadores são normalizados sem distinção de caixa. Valem RN-01 a RN-05, incluindo os validadores nativos do Django.

Exemplo do perfil devolvido ao titular no cadastro e em GET /users/me/. O e-mail é privado.

```json
{"id":1,"username":"eco_01","email":"pessoa@example.com","display_name":"Pessoa","bio":"","avatar":null}
```

- 400 para campos inválidos ou ausentes, com mensagens por campo. Duplicidade de username ou e-mail retorna `{"detail":"Nome de usuário ou e-mail já cadastrado."}`.
- 401 com `WWW-Authenticate: Token` para autenticação ausente ou inválida em rotas protegidas. Credenciais de login incorretas, conta inexistente ou inativa recebem a mesma resposta `{"detail":"Credenciais inválidas."}`.
- 405 para método não permitido em uma rota autenticada. As respostas das oito operações usam `Cache-Control` com `no-store`.

### Perfil e foto

Envie `{"display_name":"Ana"}` ou `{"bio":"Estudante"}` para editar um campo isoladamente. Também é possível enviar ambos. Nome obrigatório quando enviado (1–50 caracteres), biografia até 160. Use `{"bio":""}` para limpar. Objeto vazio, campos extras e valores inválidos retornam 400.

Para enviar ou substituir a foto use o campo `avatar` em multipart. JPEG (.jpg ou .jpeg), PNG e WebP até 2.097.152 bytes. Extensão, conteúdo e tipo MIME precisam corresponder. Apenas um arquivo. Dados inválidos retornam 400 e JSON no upload retorna 415. A resposta inclui a URL de mídia em `avatar`. Após remoção, GET retorna `avatar: null`. O cliente exibirá a imagem padrão. As edições preservam a senha e o token.

### Troca de senha

Envie `POST /api/v1/auth/change-password/` com `Authorization: Token <chave>` e `Content-Type: application/json`. Os valores abaixo são marcadores.

```json
{
  "current_password": "<senha atual>",
  "new_password": "<nova senha>",
  "new_password_confirm": "<nova senha>"
}
```

A API identifica a conta exclusivamente pelo token. Os campos preservam espaços. A nova senha deve coincidir com a confirmação, diferir da atual e passar nos validadores do Django para o titular. Não envie campos do perfil ou identificadores de conta.

| HTTP | Comportamento |
| --- | --- |
| 204 | Corpo vazio. Descarte a chave revogada e faça login com a senha nova. |
| 400 | Campo ausente, senha atual incorreta, confirmação divergente, senha repetida ou rejeitada pelos validadores. Para um erro de campo, o JSON associa o nome a uma lista de mensagens. A senha e o token continuam válidos. |
| 401 | Token ausente, inválido ou revogado. A conta não é alterada. |

Uma confirmação divergente retorna `{"new_password_confirm":["As senhas não coincidem."]}`. Nenhuma resposta de validação inclui os valores de entrada, o hash ou a chave.

## Lote B

Todas as operações abaixo exigem `Authorization: Token <chave>`. As URLs são relativas a `/api/v1/`. O usuário exibido em listas e em `author` contém apenas `id`, `username`, `display_name` e `avatar` (URL ou null). Autoria, seguidor e titular da curtida vêm do token.

### Relacionamentos

| Método | Caminho | Operação |
| --- | --- | --- |
| PUT | `/users/{id}/follow/` | Seguir (idempotente) |
| DELETE | `/users/{id}/follow/` | Deixar de seguir (idempotente) |
| GET | `/users/{id}/followers/` | Listar seguidores |
| GET | `/users/{id}/following/` | Listar seguidos |

### Publicações e feed

| Método | Caminho | Operação |
| --- | --- | --- |
| POST | `/posts/` | Criar post textual |
| GET | `/posts/{id}/` | Obter post |
| PATCH | `/posts/{id}/` | Editar próprio post |
| DELETE | `/posts/{id}/` | Excluir próprio post (ou moderador) |
| GET | `/users/{id}/posts/` | Posts do perfil |
| GET | `/feed/` | Posts de seguidos, com cursor |

### Curtidas e comentários

| Método | Caminho | Operação |
| --- | --- | --- |
| PUT | `/posts/{id}/like/` | Curtir (idempotente) |
| DELETE | `/posts/{id}/like/` | Descurtir (idempotente) |
| GET | `/posts/{id}/comments/` | Comentários do post |
| POST | `/posts/{id}/comments/` | Criar comentário |
| PATCH | `/comments/{id}/` | Editar comentário **próprio** |
| DELETE | `/comments/{id}/` | Excluir — autor do comentário, autor do post ou moderador |

### Entradas e respostas

- PUT e DELETE de follow e like não precisam de corpo. Retornam 204 inclusive em repetição para um alvo existente. O vínculo é unilateral. Seguir a si próprio retorna 400. É permitido curtir o próprio post.
- POST e PATCH de post ou comentário recebem unicamente `{"content":"Texto"}`. Entre 1 e 280 caracteres incluindo espaços e quebras de linha. Texto inteiramente em branco, campos extras (inclusive author_id, foto ou resposta aninhada) e tipos inválidos retornam 400. POST devolve 201 e PATCH devolve 200 com o objeto. A criação deixa edited_at nulo. A edição registra edited_at e mantém created_at.
- GET de detalhe retorna 200. A contagem de curtidas está em like_count no detalhe, no perfil e no feed. comment_count conta os comentários e liked_by_me indica a curtida do titular. Comentários contêm id, post_id, author, content, created_at e edited_at.
- DELETE de post ou comentário autorizado devolve 204. A exclusão do post remove curtidas e comentários associados. Permissões Django `posts.delete_post` e `interactions.delete_comment` autorizam as respectivas exclusões. Ser staff isoladamente não basta. Somente o autor do conteúdo edita. O autor do post também pode excluir comentários de terceiros nesse post.
- 401 para chave ausente, inválida ou revogada. 403 para alteração ou exclusão sem permissão. 404 para recurso ausente. 405 para método não oferecido. Nenhum GET global de posts. Erros inesperados tratados pelo DRF usam o 500 genérico do Lote A.

## Catálogo de rotas candidatas

### Contas e perfil

| Método | Caminho | Operação | Acesso esperado |
| --- | --- | --- | --- |
| DELETE | `/users/me/` | Excluir conta após confirmação | Titular |
| GET | `/users/` | Buscar/listar usuários (`?search=`) | Autenticado |
| GET | `/users/{username}/` | Perfil por username | Autenticado |

### Moderação

| Método | Caminho | Operação |
| --- | --- | --- |
| POST | `/reports/` | Denunciar um post **ou** comentário |

Django Admin poderá atender a gestão de denúncias da v1.0, sem criar uma API administrativa pública adicional.

## Exemplos de payload

### Criar publicação

**Requisição:** `POST /api/v1/posts/`

```json
{ "content": "Meu primeiro eco!" }
```

**Resposta ilustrativa de criação** (`201 Created`)

```json
{
  "id": 123,
  "author": { "id": 7, "username": "exemplo", "display_name": "Pessoa Exemplo", "avatar": null },
  "content": "Meu primeiro eco!",
  "created_at": "2026-12-16T12:00:00Z",
  "edited_at": null,
  "like_count": 0,
  "comment_count": 0,
  "liked_by_me": false
}
```

Os valores do exemplo são fictícios, não representam dados ou IDs existentes.

### Edição parcial de perfil

`PATCH /api/v1/users/me/` com **somente** o campo desejado:

```json
{ "display_name": "Novo nome" }
```

Nenhum campo não modificado precisa ser reenviado. A senha já possui endpoint e validação independentes.

### Denúncia

`POST /api/v1/reports/` (formato proposto, a validar):

```json
{ "target_type": "comment", "target_id": 345, "reason": "spam", "description": "" }
```

No banco, `target_type` será convertido para `post_id` **ou** `comment_id`, nunca ambos. Categorias aceitas e mensagens não foram finalizadas.

### Paginação do feed

GET das listas retorna 200 com até 20 itens. Exemplo de feed sem seguidos ou sem publicações disponíveis

```json
{ "results": [], "next": null, "previous": null }
```

Siga as URLs de next e previous quando presentes. O cursor é opaco, assinado e vinculado ao titular e caminho. Um cursor inválido retorna 400. Feed, posts do perfil e vínculos seguem `created_at DESC, id DESC`. Comentários usam ordem crescente pelos mesmos campos. A página seguinte parte estritamente depois do último par, sem deslocamento por posição. O feed consulta a cada página somente autores ativos seguidos, inclusive posts anteriores ao vínculo. Unfollow retira esse autor. Publicações próprias ficam no perfil. Para ver conteúdo novo no topo, recarregue a primeira página. Não há snapshot entre requisições.

## Autorização por operação

- Não autenticado: somente cadastro e login (ou conteúdos públicos **após decisão explícita**).
- Editar post: só autor. Excluir post: autor ou moderador autorizado.
- Editar comentário: só autor do comentário.
- Excluir comentário: autor do comentário **OU** autor do post **OU** moderador autorizado.
- Atualização de perfil, senha, avatar ou exclusão de conta: só titular.
- Idempotência de follow e like deve ser testada junto das constraints únicas.

## Códigos propostos para as rotas futuras

| HTTP | Condição típica |
| --- | --- |
| 400 | Dados inválidos, texto acima do limite, avatar não permitido |
| 401 | Autenticação ausente ou inválida |
| 403 | Autenticado sem permissão; falha de CSRF quando aplicável |
| 404 | Recurso não encontrado, ou ocultado conforme política escolhida |
| 409 | Conflito de unicidade se mapeado explicitamente |
| 429 | Limitação de requisições, se configurada |
| 500 | Erro interno; nunca retornar stack trace em produção |

**Os códigos definitivos devem ser documentados conforme os handlers efetivamente implementados**, inclusive particularidades de autenticação do DRF. Não prometer `401` universal sem configurar autenticadores.

## OpenAPI

Documentar endpoints reais via `drf-spectacular` somente após codificação. Incluir autenticação, schemas, permissões, status e exemplos que correspondam às respostas reais. Atualizar este contrato quando o comportamento mudar.
