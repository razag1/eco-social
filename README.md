# Eco — rede social de microblogging

> **TCC Full Stack Python — EBAC** · 28/12/2026 · Gate 05 em andamento.

O Eco é uma rede social de microblogging de identidade **clássica e minimalista**, com destaque **violeta**. O produto permite cadastro, autenticação, perfis editáveis, relacionamentos entre usuários, publicações textuais, curtidas e comentários. O feed mostra **somente postagens de pessoas seguidas**.

Este repositório reúne as decisões dos Gates 00–04 e a preparação local do back-end. Consulte o [guia de ambiente](docs/operacao/AMBIENTE.md) para configurar a chave de desenvolvimento e repetir as verificações.

## Leitura inicial (ordem recomendada)

1. [PROJECT_CONTEXT.md](PROJECT_CONTEXT.md) — resumo operacional de uma página, hierarquia das fontes e pendências.
2. [docs/ebac/CONFORMIDADE.md](docs/ebac/CONFORMIDADE.md) — matriz de rastreabilidade do enunciado.
3. [ROADMAP.md](ROADMAP.md) — sequência de Gates e condições de saída.
4. [docs/produto/REQUISITOS.md](docs/produto/REQUISITOS.md) e [REGRAS_DE_NEGOCIO.md](docs/produto/REGRAS_DE_NEGOCIO.md).
5. [docs/arquitetura/VISAO_GERAL.md](docs/arquitetura/VISAO_GERAL.md), [MODELO_DE_DADOS.md](docs/arquitetura/MODELO_DE_DADOS.md) e [API_REST.md](docs/arquitetura/API_REST.md).
6. [docs/interface/TELAS_E_FLUXOS.md](docs/interface/TELAS_E_FLUXOS.md) e [ESTADOS_E_ACESSIBILIDADE.md](docs/interface/ESTADOS_E_ACESSIBILIDADE.md).
7. [docs/qualidade/PLANO_DE_TESTES.md](docs/qualidade/PLANO_DE_TESTES.md) e [docs/operacao/ENTREGA_E_DEPLOY.md](docs/operacao/ENTREGA_E_DEPLOY.md).

Índice completo: [docs/INDEX.md](docs/INDEX.md). Processo de contribuição: [CONTRIBUTING.md](CONTRIBUTING.md).

## Status e escopo

| Item | Situação |
| --- | --- |
| Enunciado EBAC e decisões de produto | Documentados |
| Gates 00 a 04 | Aprovados em planejamento |
| Gates 05.6 e 05.7 | Django e DRF com `accounts.User` e PostgreSQL em Docker. Migrações aplicadas localmente. |
| Repositório | `origin` local aponta para [razag1/eco-social](https://github.com/razag1/eco-social). Publicação do back-end pendente. |
| Testes locais | [12 testes de modelo passaram em PostgreSQL](docs/qualidade/REGISTRO_DE_EVIDENCIAS.md) |
| URL de deploy | Não disponível |
| Data limite de entrega | Não informada |

## Tecnologias planejadas

- **Obrigatórias pelo enunciado:** Python + Django, API REST, banco de dados, front-end permitido (React escolhido).
- **Escolhas de projeto:** Django REST Framework, React + TypeScript, PostgreSQL, Poetry, Docker, GitHub Actions, pytest, Playwright, OpenAPI. As versões conferidas do back-end constam no guia de ambiente.
- **Estrutura aprovada:** monolito modular para o back-end, front-end desacoplado, um repositório (monorepo).
- **Infraestrutura:** alternativas gratuitas em estudo; fornecedor, franquias e custo zero **não garantidos**.

## Funcionalidades fora da v1.0

Imagens em publicações, vídeos, mensagens diretas, notificações em tempo real, republicações e mecanismos de recomendação. **Foto de perfil é obrigatória** e permanece na v1.0.

## Regras de contribuição e manutenção

- Não modificar escopo obrigatório sem confrontar o [enunciado](docs/ebac/ENUNCIADO_FORNECIDO.md).
- Alterações de regras, contratos e permissões devem atualizar documentação, testes e matriz EBAC na mesma entrega.
- Não registrar como feito o que ainda está somente planejado.
- Não armazenar senhas, chaves ou dados reais no código ou na documentação.
- Cada tarefa deve possuir identificador, dependências, critérios de aceitação e evidência de verificação.
