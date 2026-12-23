# Telas, rotas e fluxos — Gate 04 aprovado

**Status:** especificação aprovada, protótipos conceituais, **não implementados**.

## Mapa de interface

| ID | Tela ou componente | Campos/ações principais | Relacionamento EBAC |
| --- | --- | --- | --- |
| UI-01 | Login | E-mail ou username, senha, erro, entrar, ir para cadastro | EB-01 |
| UI-02 | Cadastro | Username, display name, e-mail, senha, confirmação, erros | EB-01 |
| UI-03 | Feed | Composer, lista só seguidos, paginação, vazio/erro | EB-04/05 |
| UI-04 | Criar/editar post | Campo texto 280, contador, botão abaixo; edição própria | EB-05 |
| UI-05 | Detalhe de post/comentários | Ler, curtir, comentar, editar/excluir permissões | EB-05/06 |
| UI-06 | Perfil próprio/terceiros | Avatar, biografia, posts, follow ou editar | EB-02/03 |
| UI-07 | Editar perfil | **Independentemente** nome, avatar e biografia | EB-02 |
| UI-08 | Alterar senha | Atual, nova, confirmar; formulário independente | EB-02 |
| UI-09 | Seguidores e seguidos | Listas, avatars, username, seguir | EB-03 |
| UI-10 | Busca | Pesquisa nome/username, resultados vazios | Extra |
| UI-11 | Configurações | Tema claro/escuro/automático, logout, senha | Extra |
| UI-12 | Denunciar | Alvo único, motivo, confirmação | Extra |
| UI-13 | Excluir conta | Confirmação + senha atual | Extra |
| UI-14 | Django Admin | Moderação de conteúdos/denúncias | Extra |

## Fluxos verificáveis

### Jornada A — criar conta e entrar

`UI-02 Cadastro → validar → conta criada → UI-01 Login → autenticar → UI-03 Feed`. Sucesso de cadastro não significa login implícito: redirecionamento/auto-login definitivo deve corresponder ao que for codificado; proposta atual prevê tela de login após cadastro.

### Jornada B — editar perfil, sem dependências

`UI-06 → UI-07 → alterar só nome → salvar` ou `alterar só avatar → salvar` ou `UI-08 → senha atual + nova + confirmação`. **Outros campos não obrigatórios em atualizações individuais.** Biografia pode ser apagada.

### Jornada C — seguir e visualizar conteúdo

`UI-10 → UI-06 Perfil de terceiro → seguir → contagens/listas atualizadas → UI-03 Feed`. Ao deixar de seguir, posts desse usuário deixam de constar do feed. Abrir listas UI-09 a partir de contadores do perfil.

### Jornada D — CRUD de post

`UI-03 / UI-04 → digitar 1–280 → Publicar (abaixo do texto) → confirmação → exibir no próprio perfil`. Menu `⋯` no próprio post permite edição e exclusão com confirmação. Conteúdo editado mostra marcador; date original preservada.

### Jornada E — comentários e exclusão especial

`UI-05 → adicionar comentário → contagem atualizada`. Para excluir: verificar se solicitante é autor do comentário, autor do post ou moderador autorizado. Quem é apenas autor do post **não edita** comentário de terceiro. Abrir confirmação antes de delete. Caso não autorizado, API nega mesmo que haja manipulação da interface.

### Jornada F — feed

Carregar até 20 posts ordenados, mostrar apenas seguidos, buscar próximos via cursor, impedir duplicação e invalidar feed quando follows mudarem. Estado vazio se não segue ninguém, sem inventar publicações de não seguidos.

### Jornada G — busca/temas/moderação

Busca por nome e username; selecionar tema claro/escuro/automático com persistência local; denunciar post ou comentário, que fica pendente no Django Admin.

### Jornada H — excluir conta

`UI-11 → UI-13 → confirmar e autenticar → excluir conforme política → logout`. Sem undo da conta na v1.0; mostrar aviso explícito.

## Ações e menus coerentes

- Desktop: lateral Início, Explorar, Perfil, Ajustes; feed centro, sugestões na direita quando couber.
- Mobile: Início, Busca, Perfil, Configurações na barra inferior. Criar post pelo editor do feed.
- Perfil próprio: `Editar perfil`; perfil alheio: `Seguir`/`Seguindo`.
- Menu de post próprio: `Editar` e `Excluir`. Menu de terceiro: `Denunciar` e operações permitidas.
- Menu do comentário próprio: `Editar` e `Excluir`. Menu de comentário alheio em **post próprio**: `Excluir` e, conforme política, `Denunciar`; **nunca `Editar`**.

## Situações ainda não prototipadas em alta fidelidade

Fluxos de upload real, API login/CSRF, estados de todos os formulários, animações, cópia final das mensagens, persistência de tema. São **tarefas futuras** de desenvolvimento/verificação, não lacunas do enunciado em planejamento.
