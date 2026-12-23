# Design system — Eco, Gate 04 aprovado

## Identidade

Marca: **eco.** · Identidade: **clássica/minimalista** · Destaque **violeta** · Idioma pt-BR · Slogan sugerido: "Toda voz pode ecoar."

## Tokens iniciais de cor

| Token | Claro | Escuro |
| --- | --- | --- |
| Fundo | `#F7F7FA` | `#101116` |
| Superfície | `#FFFFFF` | `#1B1C24` |
| Texto primário | `#171923` | `#F6F5FB` |
| Texto secundário | `#565B69` | `#BCB9CA` |
| Bordas | `#DADCE5` | `#393A46` |
| Destaque/botão | `#6246D4` | `#B6A4FF` |
| Texto sobre botão | `#FFFFFF` | `#13111C` |

Contraste do par destaque/botão: aproximadamente **6,28:1** no claro e **8,66:1** no escuro (cálculo WCAG); demais combinações devem ser avaliadas durante implementação.

## Tipografia, espaços e ícones

- Fonte planejada: Inter, com fallback sans-serif; sem arquivos de fonte incluídos.
- Base de espaçamento: 4, 8, 12, 16, 24, 32 px.
- Raio: 8–16 px para painéis; botões principais podem ser arredondados completamente.
- Ícones: Lucide; nunca depender apenas do ícone sem rótulo acessível.
- Animações sutis e respeitando `prefers-reduced-motion`.

## Padrões responsivos iniciais

| Layout | Largura proposta | Navegação | Conteúdo |
| --- | --- | --- | --- |
| Mobile | menor que 768 px | Barra inferior: Início, Busca, Perfil, Configurações | Uma coluna |
| Tablet | 768–1199 px | Lateral compacta | Conteúdo principal |
| Desktop | a partir de 1200 px | Lateral completa | Feed central (até ~640 px) + coluna complementar |

Valores são referências iniciais; adaptar a layouts reais e zoom, sem scroll lateral para conteúdo normal. **Não introduzir o quinto ícone inferior de criação sem nova aprovação.**

## Componentes padrão

`AppShell`, `Topbar`, `Sidebar`, `BottomNavigation`, `PostComposer`, `PostCard`, `CommentItem`, `ProfileHeader`, `FollowButton`, `Avatar`, `TextField`, `PasswordField`, `ThemeSelector`, `ConfirmDialog`, `Feedback`, `LoadingSkeleton`, `EmptyState`, `PaginationControl`.

Os nomes acima são **sugestões para nomenclatura futura**, não componentes existentes.

## Regra visual obrigatória por decisão do usuário

**O botão `Publicar` fica sempre ABAIXO da caixa de texto, alinhado à direita; o contador `n/280` fica abaixo à esquerda.** Não criar botão flutuando sobre a área digitada. Aplicar em desktop, tablet e celular. Desabilitar quando vazio/apenas espaços ou maior que 280 caracteres; bloquear envio duplicado.

## Composição de uma publicação

Autor/avatar, username, horário, texto, ações de comentário/curtida, menu `⋯` com opções autorizadas. Quando editada, indicar edição. Sem fotos anexadas na v1.0. Conta e interação acessíveis por teclado.
