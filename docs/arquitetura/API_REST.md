# API REST — Eco v1

A base é `/api/v1/`. Apenas as quatro operações de 06.1 abaixo foram implementadas. As demais são propostas.

## Convenções

- Respostas JSON para operações comuns; `multipart/form-data` apenas para avatar.
- HTTPS em produção; nunca devolver senha/hash, cookies sensíveis ou campos internos do Django.
- Erros previsíveis, com status HTTP apropriado; mensagens úteis sem revelar existência de contas no login.
- Usuários acessados por `username` em perfis públicos e por `id` em relações. **Confirmar coerência e estabilidade** antes da implementação.
- Datas em ISO 8601 com fuso/UTC; o front-end formata para pt-BR.
- A [ADR-004](../adr/ADR-004-auth-pendente.md) define o token nativo do DRF. Envie JSON com `Content-Type: application/json`. Use HTTPS em produção.

## Contrato implementado no Gate 06.1

| Método e caminho completo | Entrada | Sucesso |
| --- | --- | --- |
| POST /api/v1/auth/register/ | JSON com username, email, display_name e password obrigatórios | 201 com o próprio perfil, sem emissão de token |
| POST /api/v1/auth/login/ | JSON com identifier (username ou e-mail) e password | 200 com `{"token":"<chave>"}` |
| GET /api/v1/users/me/ | Token obrigatório, sem corpo | 200 com o próprio perfil |
| POST /api/v1/auth/logout/ | Token obrigatório, sem corpo | 204 sem conteúdo. Revoga a chave compartilhada. |

Cadastro e login dispensam autorização. Omita a credencial anterior nesses pedidos. Para as duas rotas protegidas use `Authorization: Token <chave>`. Sessão e Bearer não autenticam. O login reutiliza a chave ativa. Depois do logout, um novo login emite outra chave.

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
- 405 para método não permitido em uma rota autenticada. As respostas dos quatro endpoints usam `Cache-Control` com `no-store`.

## Catálogo de rotas candidatas

### Contas e perfil

| Método | Caminho | Operação | Acesso esperado |
| --- | --- | --- | --- |
| POST | `/auth/change-password/` | Trocar senha com senha atual | Autenticado |
| PATCH | `/users/me/` | Alterar nome e/ou biografia (partial) | Titular |
| PATCH | `/users/me/avatar/` | Upload ou troca da foto | Titular |
| DELETE | `/users/me/avatar/` | Retirar foto | Titular |
| DELETE | `/users/me/` | Excluir conta após confirmação | Titular |
| GET | `/users/` | Buscar/listar usuários (`?search=`) | Autenticado |
| GET | `/users/{username}/` | Perfil por username | Autenticado |

> O contrato de upload do avatar e de atualização parcial permanece em análise.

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

### Moderação

| Método | Caminho | Operação |
| --- | --- | --- |
| POST | `/reports/` | Denunciar um post **ou** comentário |

Django Admin poderá atender a gestão de denúncias da v1.0, sem criar uma API administrativa pública adicional.

## Exemplos **ilustrativos** de payload — não implementados

### Criar publicação

**Requisição:** `POST /api/v1/posts/`

```json
{ "content": "Meu primeiro eco!" }
```

**Resposta sugerida:** `201 Created`:

```json
{
  "id": 123,
  "author": { "id": 7, "username": "exemplo", "display_name": "Pessoa Exemplo" },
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

Nenhum campo não modificado precisa ser reenviado. A senha terá endpoint e validação independentes.

### Denúncia

`POST /api/v1/reports/` (formato proposto, a validar):

```json
{ "target_type": "comment", "target_id": 345, "reason": "spam", "description": "" }
```

No banco, `target_type` será convertido para `post_id` **ou** `comment_id`, nunca ambos. Categorias aceitas e mensagens não foram finalizadas.

### Paginação do feed

`GET /api/v1/feed/?cursor=<token>` — token opaco; não inventar composição. Sugestão de resposta:

```json
{ "results": [], "next": null, "previous": null }
```

**Contrato de paginação definitivo será definido com o paginador escolhido no DRF**, garantindo `created_at DESC, id DESC` e ausência de publicações de não seguidos.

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
