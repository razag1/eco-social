# Arquitetura de software — proposta aprovada

## Visão

Back-end **monolito modular Django REST Framework**, interface **React + TypeScript desacoplada** e **monorepo**. Sem microsserviços. Banco PostgreSQL e storage de avatares independente do banco. O conteúdo de post fica no PostgreSQL; a foto é referenciada por chave/URL controlada e armazenada externamente após escolha do fornecedor.

```mermaid
flowchart TB
    U["Navegador: desktop/tablet/mobile"] --> FE["React + TypeScript"]
    FE -->|"HTTPS + JSON / API REST"| API["Django REST Framework"]
    subgraph BE["Back-end modular"]
      ACC["accounts"]
      REL["relationships"]
      POS["posts"]
      INT["interactions"]
      FED["feed"]
      MOD["moderation"]
    end
    API --> ACC
    API --> REL
    API --> POS
    API --> INT
    API --> FED
    API --> MOD
    BE --> DB[(PostgreSQL)]
    ACC --> MEDIA["Storage: somente avatar"]
```

## Divisão de módulos Django

| Módulo | Dono dos dados | Operações |
| --- | --- | --- |
| `accounts` | `User` | Cadastro, login, perfil, avatar, senha, exclusão |
| `relationships` | `Follow` | Seguir, deixar de seguir, listas |
| `posts` | `Post` | CRUD textual e ownership |
| `interactions` | `Like`, `Comment` | Curtidas, comentários e autorização |
| `feed` | **nenhuma tabela própria** | Consulta por seguidos e cursor |
| `moderation` | `Report` | Denúncias e revisão administrativa |
| `config` / `core` | Configurações compartilhadas | Rotas, settings, erros comuns |

## Organização de responsabilidades

- **Router/URL:** encaminhamento para endpoint correto.
- **View/ViewSet:** autenticação, permissões, orquestração HTTP e códigos de resposta.
- **Serializer:** validação/formatação, sem usar apenas UI como barreira.
- **Service (somente quando útil):** regra de negócio não trivial, operações atômicas, dependências entre apps.
- **Model/ORM:** entidades, relações, constraints, índices e consistência.

Não introduzir padrões adicionais sem justificativa. ORM não substitui testes de consultas. A camada `feed` não duplica registros por seguidor.

## Front-end orientado a funcionalidades

```text
frontend/src/
  app/
  components/
  features/{auth,profile,posts,comments,relationships,feed,moderation}/
  hooks/
  layouts/
  pages/
  services/
  styles/
  types/
  utils/
```

TanStack Query para cache/invalidação de chamadas HTTP; React para estado visual; React Router para rotas; Bootstrap/SCSS/BEM para estilo. Não há necessidade confirmada de Redux.

## Stack aprovada / ponto de validação

- Python, Django (família **5.2 LTS** proposta), DRF, Poetry, psycopg, Pillow, drf-spectacular, Gunicorn.
- React, TypeScript, Vite, React Router, TanStack Query, Bootstrap 5, SCSS, Lucide.
- PostgreSQL, Docker/Compose, Git e GitHub Actions, pytest, Vitest, Playwright.
- A versão efetiva de **Python** e as versões de bibliotecas devem ser fixadas **após 05.1–05.2**, conforme compatibilidade; não assumir Python 3.13 ou 3.14 instalado sem auditoria.

## Padrões de evolução

- API versionada em `/api/v1/`.
- Não cachear ou misturar posts de não seguidos no feed.
- Identificadores estáveis; `username` é apelido, não chave primária.
- Transações onde operações relacionadas precisem ser atômicas.
- Evitar N+1 (`select_related`, `prefetch_related` quando fizer sentido).
- Versionar decisões importantes em [`../adr/`](../adr/).

## Escolhas abertas

Persistência do token no cliente, contratos HTTP das rotas futuras, fornecedor de deploy e media, manejo detalhado de relatórios e política de privacidade. Não tratar essas decisões como implementadas.
