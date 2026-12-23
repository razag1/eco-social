# Estados de interface e acessibilidade

**Meta extra:** WCAG 2.2 AA (não exigida literalmente no enunciado fornecido). O atendimento só poderá ser alegado após testes reais.

## Estados comuns

| Estado | Representação | Regra técnica |
| --- | --- | --- |
| Padrão | Conteúdo e botões disponíveis | Rótulos, hierarquia e ações claras |
| Carregamento | Indicador de progresso | Impedir envios duplicados sem bloquear tudo |
| Sucesso | Mensagem concisa com ação feita | Só após confirmação do servidor |
| Validação | Erro junto ao campo e instrução | Indicar campo programaticamente inválido |
| Erro de rede | Aviso + tentar novamente | Manter texto não enviado quando possível |
| Não autorizado | Feedback seguro | Não revelar recursos restritos |
| Vazio | Orientação contextual | Não preencher feed com não seguidos |
| Confirmar | Diálogo para ações destrutivas | Gerir foco e retorno após fechamento |
| Sessão expirada | Aviso e acesso ao login | Não apagar rascunho sem necessidade |

## Requisitos de acessibilidade

- Contraste de texto normal >= 4,5:1, texto grande >= 3:1; componentes visuais essenciais >= 3:1 onde aplicável.
- Foco visível, ordem lógica de Tab, Esc em diálogos, Enter/Espaço conforme semântica.
- Rótulos `<label>`, `aria-describedby` para instruções/erros, associação de alertas e `aria-live` quando apropriado.
- Layout refluindo a 320 CSS px de largura; teste com zoom 200% e dispositivos móveis.
- Área de toque confortável sugerida 44×44 px; critério WCAG 2.2 2.5.8 trata mínimo de 24×24 CSS px com exceções/espaçamento.
- Suporte a preferência do usuário por redução de movimento; não depender exclusivamente de cor.
- Senhas: permitir mostrar/ocultar com nome acessível, sem exibir senhas em logs.
- Botão de excluir comentário com nome contextual como `Excluir comentário de Bruno`.

## Validação de formulários

1. Validar antes de enviar quando apropriado (não punir enquanto usuário digita sem contexto).
2. Em erro, mostrar texto explicando *o que corrigir*.
3. Após tentativa inválida, colocar foco no primeiro campo inválido ou resumo acionável.
4. Repetir validações no servidor e mapear erros retornados aos campos.

## Matriz de cenários que requerem estado vazio/erro

- Login: credenciais inválidas, sessão expirada, rede indisponível.
- Perfil: nenhuma foto, erro ao salvar, avatar inválido/tamanho > 2 MB.
- Feed: nenhum seguido, seguidos sem publicações, paginação sem próximas páginas, falha de API.
- Busca: texto vazio, zero resultados, carregamento, falha.
- Curtidas/follows: erro e reversão de alteração otimista.
- Comentários e posts: vazio, limite 280, exclusão abortada, permissão negada, falha de rede.
- Tema: todas as informações legíveis no claro e escuro.

## Testes planejados

Ferramentas sugeridas: axe-core, Lighthouse, Playwright, NVDA (Windows), TalkBack (Android) e revisão manual de teclado, contraste, ordem de foco, zoom e semântica. Teste automatizado **não** comprova sozinho conformidade WCAG.

Fontes: https://www.w3.org/TR/WCAG22/ e https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum .
