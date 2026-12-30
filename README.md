# Eco — rede social de microblogging

> **TCC Full Stack Python — EBAC** · 28/12/2026 · Gate 05 concluído e aprovado.

O Eco é um projeto de microblogging. A versão planejada inclui perfis, publicações, curtidas, comentários e feed exclusivo das pessoas seguidas. Hoje há um modelo de usuário Django, PostgreSQL local e uma tela inicial React. A [API de contas](docs/arquitetura/API_REST.md) permite cadastro, login, logout, edição independente de nome, biografia, avatar e senha e consulta do próprio perfil. A interface ainda não consome essas rotas e os fluxos sociais continuam planejados.

## Execução local no Windows

Use PowerShell, Git, Python 3.14, Poetry 2.5, Node.js 24 com npm e Docker Desktop com contêineres Linux. Veja as [versões verificadas](docs/qualidade/REGISTRO_DE_EVIDENCIAS.md#gate-0510).

1. Para uma cópia nova, execute `git clone https://github.com/razag1/eco-social.git` e `Set-Location eco-social`. Se já tiver o projeto, comece na raiz.
2. Siga o [guia de ambiente](docs/operacao/AMBIENTE.md#desenvolvimento-local) para instalar o back-end, gerar o .env, iniciar o PostgreSQL e conferir a identidade do banco antes de migrar.
3. Em backend, execute `poetry run python manage.py runserver 127.0.0.1:8000`. A rota administrativa é `/admin/`.
4. Em outro terminal na raiz, execute `Set-Location frontend`, `npm.cmd ci` em cópia nova e `npm.cmd run dev -- --host 127.0.0.1`. Abra o endereço exibido pelo Vite. A tela inicial funciona independentemente do Django.
5. Consulte os [comandos de qualidade](docs/operacao/AMBIENTE.md#verificações-locais-de-qualidade). Para encerrar os servidores, use Ctrl+C nos respectivos terminais.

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
| Repositório | [Checkpoint d507f94](https://github.com/razag1/eco-social/commit/d507f9474f1823af8a14611bad5632e72e07bdb9) confirmado em main em 28/12/2026. |
| Testes locais | 46 testes Django passaram no [Lote A](docs/qualidade/REGISTRO_DE_EVIDENCIAS.md#lote-a). Os dois testes Vitest foram executados no Gate 05. [Aprovações de 05.2 e do Gate 05](docs/qualidade/REGISTRO_DE_EVIDENCIAS.md#encerramento-formal-do-gate-05). |
| URL de deploy | Não disponível |
| Data limite de entrega | Não informada |

## Tecnologias planejadas

- **Obrigatórias pelo enunciado:** Python + Django, API REST, banco de dados, front-end permitido (React escolhido).
- **Escolhas de projeto:** Django REST Framework, React + TypeScript, PostgreSQL, Poetry, Docker, GitHub Actions, pytest, Playwright, OpenAPI. As versões conferidas do back-end constam no guia de ambiente.
- **Estrutura aprovada:** monolito modular para o back-end, front-end desacoplado, um repositório (monorepo).
- **Infraestrutura:** alternativas gratuitas em estudo; fornecedor, franquias e custo zero **não garantidos**.

## Funcionalidades fora da v1.0

Imagens em publicações, vídeos, mensagens diretas, notificações em tempo real, republicações e mecanismos de recomendação. Oferecer a edição da foto de perfil é obrigatório. O preenchimento é opcional.

## Regras de contribuição e manutenção

- Não modificar escopo obrigatório sem confrontar o [enunciado](docs/ebac/ENUNCIADO_FORNECIDO.md).
- Alterações de regras, contratos e permissões devem atualizar documentação, testes e matriz EBAC na mesma entrega.
- Não registrar como feito o que ainda está somente planejado.
- Não armazenar senhas, chaves ou dados reais no código ou na documentação.
- Cada tarefa deve possuir identificador, dependências, critérios de aceitação e evidência de verificação.
