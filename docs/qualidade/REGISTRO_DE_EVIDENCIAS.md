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
