# Registro de evidências de execução

Registre resultados locais e de integração separadamente. Omita segredos e dados pessoais.

## Modelo para cada verificação

| Campo | Preencher somente após executar |
| --- | --- |
| ID teste / requisito | `TC-xx` / `EB-xx` |
| Data/hora | ... |
| Commit ou release | ... |
| Ambiente | Windows local / CI / produção |
| Comando ou roteiro | ... |
| Resultado | Passou / Falhou / Bloqueado |
| Evidência sem segredos | Caminho de log/captura/link |
| Falhas e issue | ... |
| Responsável pela conferência | ... |

## Histórico

### Gate 05.6 — BK-003 e BK-005

Em 28/12/2026, às 18h28 (UTC−03), no Windows, a árvore local de `main` tinha como base `1341425`. O back-end estava fora do índice do Git. O ambiente `backend/.venv` usou Python 3.14.0, Poetry 2.5.2, Django 5.2.20, DRF 3.18.3 e Pillow 13.0.0.

| Verificação em `backend/` | Resultado observado |
| --- | --- |
| `poetry check` e `poetry check --lock` | Ambos retornaram `All set!` |
| `poetry run python manage.py check` | `System check identified no issues (0 silenced).` |
| `poetry run python manage.py makemigrations accounts --dry-run` | `apps/accounts/migrations/0001_initial.py` com `+ Create model User` na prévia. A inspeção com `--verbosity 3` mostrou os campos e as constraints. |
| `poetry run python manage.py test apps.accounts.tests.UserValidationTests --verbosity 2` | 5 testes passaram. O Django informou `Skipping setup of unused database(s): default.` |
| Suíte abaixo, incluindo os 5 testes anteriores | `Ran 12 tests in 5.321s` e `OK`. SQLite em memória com um índice único de username e um de `LOWER(email)`. |
| Configuração isolada | A chave do ambiente prevaleceu sobre o arquivo local. Sem as duas fontes, a inicialização gerou `ImproperlyConfigured`. |

A suíte cobre normalização, limites, campos obrigatórios, criação de usuário e superusuário, senha protegida, autenticação nativa por username, atualização parcial e unicidade. Inclui escritas via `QuerySet.update()` que pulam o `save()`. Um JPEG truncado passou na verificação estrutural inicial. Após exigir também a decodificação pelo Pillow, o reteste rejeitou o arquivo.

Às 18h32 (UTC−03), duas verificações adicionais via `poetry run python -B -u -` passaram em memória. O Python compilou a prévia de `0001_initial` gerada por `call_command("makemigrations", "accounts", dry_run=True, verbosity=3)` com as quatro constraints explícitas do modelo. O gerenciador criou um usuário com `acreate_user` e localizou a mesma conta com `aget_by_natural_key` usando outra combinação de maiúsculas e minúsculas. A conexão SQLite não tinha a tabela `django_migrations`.

Na raiz do repositório, `git diff --check` terminou com código 0 e avisos de conversão de LF para CRLF. O comando cobre os arquivos rastreados. Uma revisão separada dos 16 arquivos não rastreados confirmou a sintaxe dos módulos Python e a ausência de espaços em fim de linha. O Git ignorou `.env` e `backend/.venv/` e mostrou `.env.example` entre os arquivos novos.

O procedimento anterior usou SQLite em memória com schema_editor.create_model(User). Naquela execução, apenas a prévia da migração foi verificada.

### Gates 05.6 e 05.7 — BK-003, BK-004 e BK-005

Em 28/12/2026, entre 18h49 e 18h52 (UTC−03), no Windows, árvore local de main sem novo commit. [Ambiente e comandos de reprodução](../operacao/AMBIENTE.md).

- O Docker Desktop estava parado. Após a inicialização, não havia contêiner ou volume do Eco. O Compose criou o serviço db, a rede e o volume exclusivos. O healthcheck ficou saudável em 127.0.0.1:55432.
- `poetry add 'psycopg[binary]@^3.2'` instalou psycopg e psycopg-binary 3.3.11. `poetry check` e `poetry check --lock` retornaram `All set!`.
- O Django gerou `accounts/0001_initial.py` com `CreateModel(User)` e dependência de `auth.0012_alter_user_first_name_max_length`. A geração usou conexão em memória, sem aplicar migrações nessa conexão.
- Antes da aplicação, eco_dev estava vazio. A consulta a pg_control_system() pelo Django confirmou o mesmo identificador do contêiner e o usuário eco_dev. Não havia test_eco_dev.
- Via `poetry run python` e `call_command`, o check de banco passou e makemigrations em modo de conferência não detectou mudanças. Após a emissão do plano, migrate aplicou 19 migrações (2 contenttypes, 12 auth, 1 accounts, 3 admin e 1 sessions). A conferência de pendências passou e showmigrations marcou todas com X.
- O executor Django criou test_eco_dev, reaplicou as migrações e executou apps.accounts. Resultado de 12 testes em 15,688 s, OK. Cobertura de campos, avatares, criação comum e administrativa, autenticação nativa, atualização parcial, duplicidades com caixa diferente e operações que ignoram save. O banco temporário foi removido ao término.
- Após `docker compose restart db`, o mesmo servidor voltou saudável. django_migrations tinha 19 registros e accounts_user estava vazia. Não havia auth_user. A consulta SQL de minúsculas e da expressão regular para ÁRVORE e árvore passou.
- pg_constraint confirmou a chave primária, UNIQUE de username e os checks accounts_username_valid, accounts_email_required e accounts_display_name_required. pg_indexes confirmou accounts_email_ci_unique sobre lower(email) e o índice auxiliar varchar_pattern_ops de username, sem outra unicidade sobre esse campo.

Evidência local de EB-10 e parcial para TC-01, TC-02, TC-04 e TC-17. O admin, os fluxos REST, as outras entidades e o deploy não foram validados.

### Gate 05.8

28/12/2026, 19h09 (UTC−03), Windows, base local `1fb25c8` em main. Verificação inicial de BK-018, RT-04 e EB-11. A tela exibe a marca e o slogan em pt-BR. Navegação, fluxos do Gate 07 e TC-18 completo continuam pendentes.

Na raiz, `npm create --yes vite@latest frontend -- --template react-ts --no-interactive --no-install` usou create-vite 9.4.2. Em frontend, `npm install --no-fund` adicionou 29 pacotes e gerou package-lock.json. Node.js 24.15.0, npm 11.14.1, React e React DOM 19.3.1, TypeScript 7.1.2, Vite 8.4.6, plugin React 6.4.0 e Oxlint 1.100.0.

| Comando em frontend | Resultado |
| --- | --- |
| `npm exec -- tsc -b` | Código 0 |
| `npm run lint` | Oxlint terminou com código 0 |
| `npm run build` | tsc -b e vite build passaram. 16 módulos e saída em dist. |
| `npm run dev -- --host 127.0.0.1 --port 5173 --strictPort` | HTTP 200 em http://127.0.0.1:5173/ |

O Edge 159.0.4402.78 em modo sem janela renderizou o título Eco, a marca eco. e o texto “Toda voz pode ecoar.”. [Captura local de 800 × 600](eco-05-8.png). O Git ignorou node_modules, dist e os arquivos tsbuildinfo em node_modules/.tmp.

### Gate 05.9

28/12/2026, 19h12–19h14 (UTC−03), Windows, main em `1fb25c8`. O Gate 05.8 estava na árvore de trabalho sem commit próprio. Os [comandos de reprodução](../operacao/AMBIENTE.md#verificações-locais-de-qualidade) usam o ambiente local.

- Em backend, `poetry add --group dev ruff` instalou Ruff 0.17.8. A primeira análise apontou espaçamento de imports, atributos de classe do Django e contextos aninhados nos testes. A seleção explícita de regras manteve os atributos e contextos existentes. Após `ruff check . --fix` corrigir dois blocos de imports e `ruff format .` formatar sete arquivos, `poetry check --lock`, `poetry run ruff check .` e `poetry run ruff format --check .` passaram (12 arquivos Python).
- `docker compose ps` indicou serviço saudável. As consultas pelo contêiner e pelo Django confirmaram eco_dev e a mesma identidade do PostgreSQL, sem test_eco_dev prévio. Via `poetry run python -u -` e `call_command('test', 'apps.accounts', verbosity=2, interactive=True)`, passaram 12 testes em 3,326 s. Após a execução, test_eco_dev estava ausente e eco_dev continuava com 19 migrações.
- Em frontend, `npm install -D prettier vitest jsdom @testing-library/react @testing-library/dom --no-fund` instalou Prettier 3.10.3, Vitest 5.1.2, jsdom 31.3.0 e Testing Library React 16.3.3 e DOM 10.4.2. `npm ci --dry-run --no-fund` confirmou o lockfile. A configuração do Oxlint 1.100.0 foi preservada.
- Após `npm run format`, passaram `npm run typecheck`, `npm run lint`, `npm run format:check`, `npm run test` e `npm run build` (16 módulos). Vitest executou 2 testes em 1,39 s. A marca eco. foi encontrada no título de nível 1 e o slogan no conteúdo principal. A execução usou DOM simulado. Fluxos completos de TC-18 e testes E2E seguem pendentes.
