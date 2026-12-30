# Plano de testes e evidências

O [Gate 05.9](REGISTRO_DE_EVIDENCIAS.md#gate-059) executou 12 testes de accounts com o executor do Django e PostgreSQL temporário. Eles cobrem partes de TC-01 a TC-04 e TC-17 no modelo. Dois testes Vitest com React Testing Library e jsdom verificaram a marca e o slogan da tela inicial, cobertura parcial de TC-18.

No [Gate 06.1](REGISTRO_DE_EVIDENCIAS.md#gate-061), TC-01 e TC-02 passaram no nível da API de contas, incluindo o logout e a revogação. TC-16 e TC-17 têm cobertura parcial para essas rotas. As verificações de dados sensíveis cobrem respostas e mensagens de aviso do Django em teste. TC-21 completo depende da infraestrutura final.

Em [06.2](REGISTRO_DE_EVIDENCIAS.md#gate-062), TC-05 passou na API local. As verificações incluem ausência de token, chave inválida, senha atual, campos obrigatórios, confirmação divergente, força e reutilização da senha, preservação do perfil, isolamento entre contas, revogação e novo login. Falha na revogação e autenticação com dados desatualizados foram simuladas. A interface de troca ainda não foi testada.

O [Lote A](REGISTRO_DE_EVIDENCIAS.md#lote-a) cobre TC-03, TC-04 e TC-05 na API. A suíte verifica edição e limpeza da biografia, limites, autorização, conteúdo e tamanho da foto, substituição e exclusão física, rollback, respostas 500 e ordem do bloqueio na atualização de hash. A disputa entre conexões PostgreSQL foi verificada separadamente. Interface, storage de produção e testes após redeploy permanecem planejados.

O [Lote B](REGISTRO_DE_EVIDENCIAS.md#lote-b) cobre TC-06 a TC-15 pela API. Inclui adulteração de autoria, permissões específicas de exclusão, cascata, ausência de credenciais nas 16 operações e paginação com datas iguais, nova inserção, remoção do limite e unfollow. TC-16 e TC-17 têm evidências locais das rotas e tabelas implementadas. As disputas de PUT para Follow e Like foram executadas separadamente da suíte.

A suíte local não cobre navegação no React, jornadas E2E no navegador, acessibilidade completa ou ambiente de produção. Os cenários que dependem dessas etapas permanecem planejados.

## Cenários rastreáveis

| ID | Cenário / condição de aceitação | Relacionamento |
| --- | --- | --- |
| TC-01 | Registrar usuário válido; duplicidade de username/e-mail rejeitada | EB-01, RN-01/02 |
| TC-02 | Login válido, inválido, logout e senha protegida | EB-01, RF-02 |
| TC-03 | Atualizar **somente** nome; foto e senha permanecem inalteradas | EB-02, RF-03 |
| TC-04 | Alterar/remover **somente** avatar; rejeitar tipo/tamanho inválido | EB-02, RF-04 |
| TC-05 | Trocar senha separadamente; recusar senha atual errada | EB-02, RF-05 |
| TC-06 | Seguir pessoa, não seguir a si mesmo, sem duplicatas | EB-03, RN-18/19 |
| TC-07 | Listas de seguidos/seguidores corretas; deixar de seguir | EB-03, RF-07/15 |
| TC-08 | A segue B mas não C: feed contém B, **não C**, mesmo se C for mais recente | EB-04, RN-24 |
| TC-09 | Não segue ninguém: feed vazio; páginas de 20 sem repetir; posts próprios no perfil | EB-04, RN-25/27 |
| TC-10 | Criar publicação 1–280; rejeitar vazio e >280 | EB-05, RN-10/11 |
| TC-11 | Ler e editar próprio post; outra pessoa não pode editar | EB-05, RF-10/11 |
| TC-12 | Excluir próprio post; negar terceiro; limpar dependências | EB-05, RN-13/16 |
| TC-13 | Like único, descurtir, contar corretamente, concorrência | EB-06, RN-31/32 |
| TC-14 | Criar/editar comentário próprio; validar 1–280 | EB-06, RN-34/36 |
| TC-15 | Dono do post apaga comentário alheio; **não edita**; terceiro indevido bloqueado | Extra RF-23, RN-39/40 |
| TC-16 | Endpoints REST retornam códigos, schemas e permissões definidos | EB-09 |
| TC-17 | PostgreSQL persiste dados, keys, constraints e transações | EB-10 |
| TC-18 | React entrega fluxos básicos e feedbacks claros | EB-11 |
| TC-19 | Sem mutação insegura por CSRF quando usar sessão | Segurança |
| TC-20 | CORS limitado às origens previstas | Segurança |
| TC-21 | API não expõe password hash, segredos ou traceback em produção | Segurança |
| TC-22 | Antispam, denúncia XOR e controle de moderador | Extra |
| TC-23 | Sem `.env`/segredos commitados; verificações CI | Segurança |
| TC-24 | Temas, mobile, teclado, foco, erros e acessibilidade | Extras |
| TC-25 | Deploy HTTPS acessível de navegador externo; persistência de DB/avatar | EB-07 |
| TC-26 | GitHub público/acessível conforme escolha, README exato e URL funcional de deploy | EB-08 |

## Conjuntos mínimos de testes E2E

1. A cria conta, efetua login e altera **só o nome**, **só a foto** e **só a senha** em operações distintas.
2. B publica e C publica; A segue apenas B; A vê B no feed, mas nunca C. Publicação própria de A aparece no próprio perfil, sem entrar automaticamente no feed.
3. A cria/edita/exclui publicação e verifica limites, edição e dependências.
4. B comenta publicação de A; A exclui comentário de B; C não consegue; A não edita comentário de B.
5. Likes idempotentes, remover like, paginação e feed vazio.
6. Fluxos móveis e teclado; conteúdo online a partir de rede externa.

## Evidência obrigatória por execução

Registrar em `REGISTRO_DE_EVIDENCIAS.md`: ambiente, data, commit, comando/roteiro, resultado, captura/log (sem segredos), issue de falha e reteste. *Não marcar testado pelo simples fato de haver roteiro.*

## Estratégia de qualidade

- Testes de unidade para validações/regras.
- Testes de integração DRF + PostgreSQL para constraints/permissões.
- E2E de jornadas essenciais.
- Ferramentas de estática e formatadores configurados no Gate 05.
- Testes manuais obrigatórios de acessibilidade; automatização é complementar.
