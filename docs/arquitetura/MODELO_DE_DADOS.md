# Modelo de dados — Gate 03 aprovado (planejamento)

## Modelo conceitual

```mermaid
erDiagram
    USER ||--o{ POST : publica
    USER ||--o{ FOLLOW : segue
    USER ||--o{ FOLLOW : e_seguido
    USER ||--o{ LIKE : curte
    USER ||--o{ COMMENT : comenta
    USER ||--o{ REPORT : denuncia
    USER |o--o{ REPORT : revisa
    POST ||--o{ LIKE : recebe
    POST ||--o{ COMMENT : possui
    POST |o--o{ REPORT : denunciado
    COMMENT |o--o{ REPORT : denunciado
    USER {
      bigint id PK
      varchar username UK
      varchar email UK
      varchar display_name
      varchar password_hash
      varchar bio
      varchar avatar
      boolean is_active
      datetime date_joined
    }
    FOLLOW {
      bigint id PK
      bigint follower_id FK
      bigint following_id FK
      datetime created_at
    }
    POST {
      bigint id PK
      bigint author_id FK
      varchar content
      datetime created_at
      datetime edited_at
    }
    LIKE {
      bigint id PK
      bigint user_id FK
      bigint post_id FK
      datetime created_at
    }
    COMMENT {
      bigint id PK
      bigint author_id FK
      bigint post_id FK
      varchar content
      datetime created_at
      datetime edited_at
    }
    REPORT {
      bigint id PK
      bigint reporter_id FK
      bigint post_id FK
      bigint comment_id FK
      bigint reviewed_by_id FK
      varchar reason
      varchar status
      datetime created_at
      datetime reviewed_at
    }
```

`ER` expressa relações; o campo `password_hash` na figura representa o campo `password` **com hash gerido pelo Django**, não um segundo campo concreto.

## Dicionário de entidades

| Entidade | Campos principais | Integridade |
| --- | --- | --- |
| `User` | `id`, `username`, `email`, `display_name`, `password`, `bio`, `avatar`, `is_active`, `date_joined` | `AbstractUser` customizado; unicidade case-insensitive de username/e-mail; 3–30 e 50/160 caracteres |
| `Follow` | `id`, `follower_id`, `following_id`, `created_at` | `(follower_id,following_id)` único e diferentes |
| `Post` | `id`, `author_id`, `content`, `created_at`, `edited_at` | 1–280 caracteres; autor FK |
| `Like` | `id`, `user_id`, `post_id`, `created_at` | `(user_id,post_id)` único |
| `Comment` | `id`, `author_id`, `post_id`, `content`, `created_at`, `edited_at` | 1–280 caracteres; sem árvore de respostas |
| `Report` | `id`, `reporter_id`, `post_id?`, `comment_id?`, `reason`, `description?`, `status`, `reviewed_by_id?`, `created_at`, `reviewed_at?` | XOR: exatamente um de `post_id`, `comment_id`; `reporter_id` e `reviewed_by_id` anuláveis conforme política de exclusão |

## Observações sobre a implementação real

1. Configurar `AUTH_USER_MODEL` antes de qualquer migração. `User` customizado deverá constar da primeira migração da app `accounts`, conforme documentação oficial Django: https://docs.djangoproject.com/en/5.2/topics/auth/customizing/ .
2. `password` **não** é armazenada em texto puro. O hash é gerenciado pelo Django.
3. `BigAutoField` como PK; `USE_TZ=True` e timestamps timezone-aware são propostas aprovadas.
4. `CharField(max_length=280)` sozinho **não** impede string composta só por espaços; validar no serializer/model, incluir testes da API.
5. `User` herdará campos de autenticação (`is_staff`, `is_superuser`, etc.); não duplicar sem necessidade.
6. A regra `Report` XOR exige `CheckConstraint` no banco, não apenas validação no formulário.
7. Índices e constraints precisam ser verificados após migração no PostgreSQL, sem duplicação dos índices já criados por `unique`/FK.

## Índices propostos

| Entidade | Índice/constraint | Justificativa |
| --- | --- | --- |
| `User` | `LOWER(username)` e `LOWER(email)` com unicidade | Pesquisa/login sem distinção de caixa |
| `Follow` | único `(follower_id,following_id)`; avaliar índice reverso `following_id` | Feed e listagem de seguidores |
| `Post` | `(author_id,created_at DESC,id DESC)` | Posts do perfil e feed |
| `Like` | único `(user_id,post_id)`; avaliar índice reverso por post | Idempotência e contagens |
| `Comment` | `(post_id,created_at,id)` | Comentários de um post |
| `Report` | `(status,created_at)` | Fila administrativa |

### Verificação de User nos Gates 05.6 e 05.7

O modelo normaliza `username` com NFKC e minúsculas. O campo tem `unique=True` para o mecanismo de autenticação do Django. Uma `CheckConstraint` exige o formato e as minúsculas, dispensando outro índice único sobre `LOWER(username)`. Para `email`, uma única `UniqueConstraint` sobre `LOWER(email)` protege a unicidade. O [catálogo PostgreSQL](../qualidade/REGISTRO_DE_EVIDENCIAS.md) confirmou os dois índices únicos e o índice auxiliar de busca por padrão gerado pelo Django.

## Política de deleção aprovada

- Post removido → cascata para comentários, likes e denúncias associadas.
- Comentário removido → denúncia(s) desse comentário removidas.
- Follow/Like removidos → apenas registro associado removido.
- Usuário removido → suas publicações, comentários, likes, follows e avatar excluídos; denúncias feitas/revisadas por ele podem preservar registro com `reporter/reviewer` anuláveis, caso o alvo permaneça.
- **Risco conhecido:** perda de histórico das denúncias em caso de deleção do conteúdo-alvo. Registrar como trade-off; política de retenção/privacidade final permanece pendente.

## Feed, sem tabela própria

Consultar `Post.author_id` pertencente aos `following_id` onde `follower_id` é o usuário autenticado. Ordenação `(created_at DESC, id DESC)`. Publicações próprias ficam no perfil e não entram no feed por padrão. Limite 20; cursor consistente e testes de empates/concorrrência.

## Validação do modelo

Criar migrações, verificar SQL e constraints, exercitar exclusões, executar testes de concorrência de follow/like e retornar apenas após conferência. A primeira migração de accounts foi aplicada no PostgreSQL local. As demais entidades continuam planejadas.
