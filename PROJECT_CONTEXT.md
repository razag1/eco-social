# Contexto rápido do projeto — leitura prioritária

**Nome:** Eco (`eco.`) · **Produto:** rede social genérica de microblogging · **Idioma:** pt-BR.  
Gates 00–04 aprovados. **Gate 05 concluído e aprovado em 28/12/2026.** O Gate 06 está em andamento. A [auditoria 05.10](docs/qualidade/REGISTRO_DE_EVIDENCIAS.md#gate-0510) confirmou PostgreSQL, 12 testes Django e 2 Vitest. O React exibe a tela inicial. O [contrato do Lote A](docs/arquitetura/API_REST.md) cobre cadastro, login, logout, edição independente de nome, biografia, avatar e senha e consulta do titular com token nativo do DRF. O [Lote B](docs/arquitetura/API_REST.md#lote-b) implementou as 16 operações sociais de BK-011 a BK-017. [Testes locais](docs/qualidade/REGISTRO_DE_EVIDENCIAS.md#lote-b) cobrem feed, publicações por perfil, relações, interações e autorização. O React ainda não consome a API.
**Fonte normativa principal:** enunciado transcrito em [`docs/ebac/ENUNCIADO_FORNECIDO.md`](docs/ebac/ENUNCIADO_FORNECIDO.md).

## Regras imutáveis da v1.0

1. Django em Python + API REST, front-end React, banco de dados relacional escolhido como PostgreSQL.
2. Cadastro e login seguro; edição **independente e opcional** de nome, **foto de perfil** e senha.
3. Seguir e deixar de seguir; exibir seguidores e seguidos; **feed somente de pessoas seguidas**, ordenado por publicação mais recente.
4. CRUD de publicações textuais de 1 a 280 caracteres; sem imagens em publicações na v1.0.
5. Curtir/descurtir e comentar publicações. **O autor da publicação pode excluir qualquer comentário nela**, além do autor do comentário e do moderador autorizado; não pode editar comentários alheios.
6. Limites de projeto: biografia até 160, username 3–30, nome até 50, comentários até 280, 20 itens/página, avatar opcional até 2 MB (validar arquivo).
7. Interface clássica/minimalista, violeta, temas claro/escuro/automático; desktop/tablet/mobile; **botão Publicar abaixo da caixa de texto**, à direita, contador à esquerda.
8. Deploy online, código no GitHub, documentação de uso e link público **obrigatórios antes da entrega**.

## Fonte de verdade e precedência

1. **Enunciado fornecido pelo estudante**: obrigatório para avaliação.
2. **Decisões expressamente aprovadas nos Gates 00–04**: escopo do Eco, sem atribuí-las à EBAC.
3. **Documentos de especificação neste pacote**: detalhamento revisável, com itens não decididos identificados.
4. **Documentação oficial de ferramentas**: orientação técnica, nunca substitui as exigências da atividade.
5. **Programa público da EBAC e PDF de Continuous Delivery do Bookstore**: evidência de contexto didático, **não** rubrica exaustiva do TCC.

Se documentos entrarem em conflito, aplicar essa hierarquia e registrar a divergência em [`docs/planejamento/DECISOES_E_PENDENCIAS.md`](docs/planejamento/DECISOES_E_PENDENCIAS.md).

## Hospedagem planejada

Em 30/12/2026, o responsável aprovou [D-16 a D-21](docs/planejamento/DECISOES_E_PENDENCIAS.md#hospedagem-e-versionamento) com orçamento estrito de **R$ 0**. React usará Render Static Site Free, Django usará Render Web Service Free, PostgreSQL ficará no Neon Free e avatares no Cloudinary Free. O versionamento continuará no GitHub gratuito. Os serviços de produção ainda não foram provisionados. A [validação das cotas e condições](docs/operacao/ENTREGA_E_DEPLOY.md) precede o deploy.

## Pontos que NÃO estão confirmados

- Contas de hospedagem, URL de deploy e data de entrega. As versões do back-end constam em [Ambiente](docs/operacao/AMBIENTE.md).
- Armazenamento da chave no cliente React e origens CORS.
- Contratos das operações futuras, plano de privacidade/moderação e validação das integrações em produção.
- Testes dos demais endpoints, integração com o React e aplicação no ar.
- Correspondência com **todas** as aulas: somente o enunciado, o PDF recebido e o programa público foram conferidos.

## Fluxo de implementação recomendado

Ler `ROADMAP.md` → localizar o `BK-xxx` em `docs/planejamento/BACKLOG.md` → verificar requisitos `RF`/`RN` e contratos → implementar um incremento → executar testes pertinentes → registrar evidências → atualizar status, docs e conformidade. Não pular gates de aprovação humana quando necessário.
