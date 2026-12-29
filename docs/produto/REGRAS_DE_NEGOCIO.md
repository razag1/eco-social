# Regras de negócio — Eco v1.0

As decisões dos Gates 01–04 permanecem aprovadas. Os [testes locais do Gate 05.6](../qualidade/REGISTRO_DE_EVIDENCIAS.md) cobrem regras de campos e senhas no modelo `User`. O [Gate 06.1](../qualidade/REGISTRO_DE_EVIDENCIAS.md#gate-061) cobre RN-01 a RN-06 e o acesso autenticado ao próprio perfil. As operações sociais continuam pendentes. As referências `RF` e `EB` vinculam as regras ao enunciado.

## Contas e perfis

| ID | Regra |
| --- | --- |
| RN-01 | `username` único e normalizado em letras minúsculas; de 3 a 30 caracteres, sem espaços, com letras, números e `_` |
| RN-02 | Cada e-mail corresponde a no máximo uma conta, com unicidade case-insensitive |
| RN-03 | Nome de exibição obrigatório no cadastro, até 50 caracteres |
| RN-04 | Senha com pelo menos 8 caracteres **e** validadores de segurança nativos do Django; não armazenar texto puro |
| RN-05 | Permitir login por e-mail ou username e senha |
| RN-06 | Usuário pode encerrar sua sessão |
| RN-07 | Operações sociais requerem autenticação; páginas públicas e visibilidade detalhada serão definidas antes de implementação |
| RN-08 | Alterar senha exige senha atual, nova senha e confirmação |
| RN-09 | Conta pode ser excluída pelo titular após verificação da senha e confirmação explícita |
| RN-43 | Alterar foto, nome, biografia ou senha **não** exige alteração dos outros dados; atualizações independentes |
| RN-44 | Foto de perfil opcional; até 2 MB, JPEG/PNG/WebP, avatar padrão quando ausente; política de redimensionamento até 512×512 px planejada |
| RN-45 | Biografia opcional de até 160 caracteres, inclusive podendo ser apagada |

## Publicações

| ID | Regra |
| --- | --- |
| RN-10 | Texto de 1 a 280 caracteres, após rejeitar conteúdo vazio/somente espaços |
| RN-11 | Rejeitar texto somente com whitespace |
| RN-12 | Somente autor pode editar a publicação |
| RN-13 | Autor ou moderador autorizado pode excluí-la |
| RN-14 | Atualização bem-sucedida registra data de edição e sinalização visual |
| RN-15 | Preservar data de criação original |
| RN-16 | Exclusão apaga curtidas, comentários e denúncias vinculadas ao post conforme política do Gate 03 |
| RN-17 | Somente texto na v1.0; **imagens de postagem não fazem parte do TCC** |

## Relacionamentos

| ID | Regra |
| --- | --- |
| RN-18 | É proibido seguir a si mesmo |
| RN-19 | O par seguidor/seguido é único |
| RN-20 | Seguir não exige aprovação do seguido |
| RN-21 | É possível deixar de seguir a qualquer momento |
| RN-22 | Relacionamentos não são automaticamente recíprocos |
| RN-23 | Listas de seguidores e seguidos acessíveis a usuários autenticados |

## Feed

| ID | Regra |
| --- | --- |
| RN-24 | Feed de notícias contém **exclusivamente posts de pessoas seguidas** |
| RN-25 | Posts próprios aparecem no perfil, não são adicionados automaticamente ao feed por serem próprios |
| RN-26 | Ordem cronológica inversa por `created_at DESC, id DESC` |
| RN-27 | Até 20 publicações por carregamento |
| RN-28 | Deixar de seguir retira posts da pessoa do feed |
| RN-29 | Seguir permite mostrar também publicações anteriores do seguido |
| RN-30 | Feed sem seguidos mostra estado vazio com orientação |

## Curtidas e comentários

| ID | Regra |
| --- | --- |
| RN-31 | Uma curtida por usuário/publicação |
| RN-32 | Curtida pode ser removida |
| RN-33 | É permitido curtir publicação própria |
| RN-34 | Um usuário pode produzir múltiplos comentários na mesma publicação |
| RN-35 | Comentário de 1 a 280 caracteres, não vazio |
| RN-36 | Usuário pode editar e excluir **seus próprios comentários** |
| RN-37 | Exibir número de curtidas e comentários, derivado das relações |
| RN-38 | Sem comentários aninhados na v1.0 |
| RN-39 | **Autor da publicação pode excluir qualquer comentário nela** |
| RN-40 | Autor da publicação **não pode editar comentário de terceiros** |
| RN-41 | Moderador autorizado pode excluir qualquer comentário |
| RN-42 | Ao excluir comentário, atualizar contagem da publicação |

## Denúncias e exclusão

- Denúncia aponta para **exatamente um** alvo: publicação **ou** comentário (nunca ambos).
- Enviar denúncia não remove conteúdo automaticamente; análise administrativa é uma melhoria aprovada.
- Exclusão definitiva de publicação/comentário (sem lixeira v1.0); denúncias do conteúdo excluído são apagadas junto, **perdendo o histórico**. Essa consequência foi aceita no Gate 03 e deve aparecer na política administrativa.
- Exclusão da conta limpa conteúdo, relacionamentos e dados associados; tratamento de denúncias *que o titular enviou* e dos registros revisados por ele deve respeitar chaves anuláveis conforme modelagem.
- Nenhuma regra de moderação suspende a necessidade de autorização no servidor.

## Permissões

| Ação | Autor do post | Autor do comentário | Terceiro autenticado | Moderador autorizado |
| --- | --- | --- | --- | --- |
| Editar post | Sim | Não, a menos que também seja autor | Não | Não por padrão; procedimento administrativo à parte |
| Excluir post | Sim | Não, a menos que também seja autor/moderador | Não | Sim |
| Criar comentário | Sim | Sim | Sim | Sim |
| Editar comentário | Somente se também for autor do comentário | Sim | Não | Somente se também for autor do comentário |
| Excluir comentário | **Sim, qualquer um no seu post** | Sim, seu próprio | Não | Sim |
| Curtir/descurtir | Sim | Sim | Sim | Sim |

**Observação:** papéis são cumulativos. Exibir/ocultar o botão não garante segurança; a API verifica autenticação, vínculo e autorização em cada requisição.
