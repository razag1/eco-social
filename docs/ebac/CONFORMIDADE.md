# Matriz de conformidade — EBAC x Eco

**Critério de leitura:** `Planejado` = coberto em documentos e protótipos, **não** implementado. A conformidade final depende de evidências de uso, testes, GitHub e deploy.

A [suíte do Lote A](../qualidade/REGISTRO_DE_EVIDENCIAS.md#lote-a) cobre as oito operações de contas no PostgreSQL. O [Lote B](../qualidade/REGISTRO_DE_EVIDENCIAS.md#lote-b) cobre 16 operações sociais. A estratégia de token e a paginação por cursor são escolhas do Eco. A entrega completa continua pendente.

| ID EBAC | Exigência do enunciado | Implementação prevista | Requisitos Eco | Tela/fluxo | Teste de referência | Estado |
| --- | --- | --- | --- | --- | --- | --- |
| EB-01 | Cadastro e login seguro | accounts com token DRF | RF-01/02 | UI-01/02 | TC-01/02 | Cadastro e login testados na API local. Interface e segurança em produção pendentes |
| EB-02 | Alteração opcional **e independente** de foto, nome, senha | `User`, avatar externo, update parcial, troca de senha isolada | RF-03/04/05 | UI-07/08 | TC-03/04/05 | Parcial. TC-03, TC-04 e TC-05 passaram na API local. Interface e validação no deploy pendentes |
| EB-03 | Seguir e listar seguidos/seguidores | `Follow`, constraints, endpoints | RF-06/07 | UI-06/09 | TC-06/07 | Parcial. Seguir e listar na API local com testes. Interface pendente |
| EB-04 | Feed só com posts de seguidos | Consulta `Post` filtrada por `Follow` | RF-08 | UI-03 | TC-08/09 | Parcial. Feed exclusivo na API local com testes. Interface pendente |
| EB-05 | CRUD de postagens (objetivo do exercício) | `Post` criar/ler/editar/excluir com ownership | RF-09/10/11/12 | UI-03/04/05 | TC-10/11/12 | Parcial. CRUD textual na API local com testes. Interface pendente |
| EB-06 | Curtidas e comentários | `Like`, `Comment` | RF-13/14 | UI-05 | TC-13/14/15 | Parcial. Curtidas e comentários na API local com testes. Interface pendente |
| EB-07 | App hospedado online | Hosting a validar no Gate 10 | RT-05 | N/A | TC-25 | Não iniciado |
| EB-08 | GitHub com instruções e link do deploy | Repositório real e README operacional | RT-06/07 | N/A | TC-26 | Parcial. Código publicado, entrega e URL pendentes |
| EB-09 | Python + Django com API REST | Back-end Django/DRF | RT-01/02 | N/A | TC-16 | Parcial. 24 operações REST testadas localmente |
| EB-10 | Banco de dados (livre escolha) | PostgreSQL | RT-03 | N/A | TC-17 parcial | Validado localmente para User, Follow, Post, Like e Comment |
| EB-11 | Front-end permitido | React (opção expressamente permitida) | RT-04 | UI-01 a UI-14 | TC-18 | Parcial. React renderiza a tela inicial |

## Auditoria dos extras aprovados (não confundir com EBAC)

| Escopo adicional | Requisitos | Estado |
| --- | --- | --- |
| Busca | RF-17 | Planejado |
| Biografia | RF-18 | Parcial. Edição e limpeza testadas na API. Interface pendente |
| Paginação e deixar de seguir/descurtir | RF-15/16/19 | API local testada. Interface pendente |
| Modo claro/escuro/automático e responsividade | RF-20/21 | Parcial. Preferência do sistema na tela inicial |
| Editar comentário próprio; dono do post apagar qualquer comentário | RF-22/23 | API local testada. Interface pendente |
| Denúncia/moderação e exclusão de conta | RF-24/25/26 | Planejado |
| Foto de perfil obrigatória **como capacidade**, não como preenchimento | RF-04 | Parcial. Upload, troca e remoção na API local. Interface e storage definitivo pendentes |
| Imagens em publicações | Fora da v1.0; **não exigidas pelo enunciado** | Adiadas |

## Pontos de controle antes da entrega

- [ ] Evidências reais dos cenários TC-01 a TC-26.
- [ ] Conta nova: cadastrar, autenticar, editar **apenas** nome, **apenas** foto e **apenas** senha.
- [ ] Usuário A segue B e não segue C: posts de B aparecem, C não; posts do próprio A não entram automaticamente.
- [ ] A consegue comentar/curtir; só donos autorizados editam/apagam; autor do post pode apagar comentários de terceiros.
- [ ] API REST comprovada com requests e documentação; modelos persistem no banco.
- [ ] Mobile e desktop demonstrados.
- [ ] URL pública estável de app **e** código GitHub com orientações fiéis à instalação real.
- [ ] Confirmar qualquer rubrica adicional da plataforma EBAC, se surgir.

## Conclusão da auditoria documental

**Não há requisito explícito do enunciado sem cobertura de planejamento.** Isto não atesta implementação, aprovação acadêmica nem aderência a todo o conteúdo de aulas não fornecidas. Ver [fontes e limites](FONTES_E_LIMITES.md).
