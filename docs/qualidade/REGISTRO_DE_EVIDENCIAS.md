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

### Gate 05.10

Auditoria de 28/12/2026, 19h18–19h21 (UTC−03). O diretório de trabalho estava limpo no início. O SHA de `git rev-parse HEAD` coincidiu com a consulta à branch main no GitHub, [d507f94](https://github.com/razag1/eco-social/commit/d507f9474f1823af8a14611bad5632e72e07bdb9). O commit reúne 05.8 e 05.9. As notas de 05.8 e 05.9 descrevem o momento anterior à publicação.

#### Matriz de compatibilidade do Gate 05.2

| Grupo | Versões observadas | Evidência |
| --- | --- | --- |
| Estação | Windows 10 Home Single Language 10.0.19045, PowerShell 7.7.0, Git 2.55.0.windows.5, VS Code 1.151.1 | Get-CimInstance Win32_OperatingSystem, $PSVersionTable, git --version, code.cmd --version |
| Python | Python 3.14.0, Poetry 2.5.2, Django 5.2.20, DRF 3.18.3, Pillow 13.0.0, psycopg e psycopg-binary 3.3.11, Ruff 0.17.8 | py -0, poetry --version, importlib.metadata, instalação e testes |
| Banco | Docker Engine 29.9.3, Compose 5.7.0, WSL 2, PostgreSQL e psql 17.12 | docker version, docker compose version, wsl.exe -l -v, docker compose exec -T db psql --version. Cliente psql ausente do PATH do Windows, disponível no contêiner. |
| Interface | Node.js 24.15.0, npm 11.14.1, React e React DOM 19.3.1, TypeScript 7.1.2, Vite 8.4.6, plugin React 6.4.0 | node -v, npm.cmd -v, npm.cmd ls --depth=0 e build |
| Qualidade web | Oxlint 1.100.0, Prettier 3.10.3, Vitest 5.1.2, jsdom 31.3.0, Testing Library React 16.3.3 e DOM 10.4.2 | lint, formatação e testes |

Compatibilidade observada nesta estação. Na auditoria, a aprovação formal ainda estava pendente. O responsável pelo projeto aprovou a matriz em 28/12/2026, conforme o [registro de encerramento](#encerramento-formal-do-gate-05).

#### Checklist de saída

| Etapa | Parecer | Evidência observada |
| --- | --- | --- |
| 05.1 | Verificada | Inventário acima. Docker Desktop em WSL 2. |
| 05.2 | Aprovada | Versões validadas em conjunto. Aprovação formal do responsável em 28/12/2026. |
| 05.3 | Verificada | 70 arquivos em HEAD, incluindo backend, frontend, docs e compose.yaml. |
| 05.4 | Verificada no escopo local | Publicação confirmada, exclusões e revisão de credenciais abaixo. |
| 05.5 | Verificada | Python em backend/.venv e reinstalação isolada pelo lockfile. |
| 05.6 | Verificada | accounts.User, CreateModel na 0001_initial aplicada, histórico consistente. |
| 05.7 | Verificada | Banco identificado, saudável, 19 migrações aplicadas e nenhuma pendente. |
| 05.8 | Verificada | Vite respondeu HTTP 200, tela renderizada nos dois temas e build concluído. |
| 05.9 | Verificada | Lint, formatação, tipos, 12 testes Django e 2 Vitest passaram. |
| 05.10 | Auditoria realizada | Parecer técnico favorável com ressalvas não impeditivas. Encerramento aprovado em 28/12/2026. |

#### Repositório e instalação isolada

- `git ls-files`, `git check-ignore -v` e leitura dos três commits alcançáveis por HEAD. As exclusões cobrem .env, .venv, caches, mídia, SQLite, node_modules e dist. A busca pelos dois valores locais e por padrões de chaves, tokens e senhas encontrou apenas dados sintéticos dos testes e a referência do Compose à variável de senha. Nenhum segredo real identificado nesse escopo. A análise não cobre forks, logs externos ou todo formato possível de credencial.
- `backend/poetry.toml` contém apenas a opção de ambiente virtual no projeto. O campo de autoria em pyproject.toml inclui nome e e-mail. Confirmar se o contato é adequado para divulgação antes da entrega.
- `git archive --format=zip HEAD backend frontend` com saída em pasta temporária e extração por Expand-Archive. Em backend, `poetry install` instalou nove pacotes do lockfile em outra .venv. `poetry run python -m pip check` passou. Com .env novo e aleatório, `poetry run python manage.py check` passou. Em frontend, `npm.cmd ci --no-fund` instalou 94 pacotes e `npm.cmd run build` passou. Nenhuma instalação existente foi substituída.
- A cópia isolada não recebeu dados de desenvolvimento. Não houve segundo cluster, recriação do volume ou instalação em outro Windows. A cópia de trabalho temporária ficou fora do repositório.

#### PostgreSQL e Django

`docker compose config --quiet`, `docker compose ps` e `docker inspect eco-social-dev-db-1` confirmaram o serviço saudável, porta 127.0.0.1:55432 e volume eco-social-dev_pgdata em /var/lib/postgresql/data. O identificador retornado por pg_control_system() via psql e Django coincidiu com o da validação anterior. A evidência de reinício está em 05.7. O serviço não foi reiniciado nesta etapa.

Em backend, `poetry check --lock`, `poetry run ruff check .` e `poetry run ruff format --check .` passaram em 12 arquivos Python. Via `poetry run python -u -`, MigrationLoader confirmou a operação inicial e o histórico. O procedimento conferiu o destino eco_dev, o usuário eco_dev, a interface local e a ausência prévia de test_eco_dev. Chamadas Django executadas após essa conferência:

```python
call_command('check', databases=['default'])
call_command('makemigrations', dry_run=True, check_changes=True, interactive=False)
call_command('migrate', check_unapplied=True, interactive=False)
call_command('test', 'apps.accounts', keepdb=True, verbosity=1)
```

Zero problemas, nenhuma alteração de modelo ou migração pendente. Passaram 12 testes em 2,747 s. **test_eco_dev foi preservado**. A consulta final confirmou 19 migrações e zero usuários no banco eco_dev.

#### Front-end

Em frontend, `npm.cmd run typecheck`, `npm.cmd run lint`, `npm.cmd run format:check`, `npm.cmd run test` e `npm.cmd run build` passaram. Vitest executou dois testes em 1,29 s. O build processou 16 módulos. `npm.cmd run dev -- --host 127.0.0.1 --port 5180 --strictPort` iniciou o servidor. Invoke-WebRequest retornou HTTP 200.

As opções iniciais de tema do Edge produziram imagens idênticas. Com emulação explícita de prefers-color-scheme no Edge, o título Eco, a marca eco. e o slogan permaneceram visíveis. Fundo e destaque corresponderam ao design aprovado no [claro](eco-05-10-light.png) (#F7F7FA, #6246D4) e no [escuro](eco-05-10-dark.png) (#101116, #B6A4FF). O teste cobre a tela inicial. Não houve validação de navegação, acessibilidade integral ou fluxos E2E.

#### Conferência final do guia

Às 19h24 (UTC−03), em backend, passaram `poetry run python manage.py check --database default`, a consulta de identidade via `manage.py shell` e `poetry run python manage.py migrate --plan` sem operações previstas. Com `poetry run python manage.py runserver 127.0.0.1:8010 --noreload`, a página /admin/login/ respondeu HTTP 200. Não houve tentativa de login. Os caminhos dos links locais da documentação foram conferidos e `git diff --check` passou.

### Encerramento formal do Gate 05

Em 28/12/2026, após a auditoria 05.10, o responsável pelo projeto comunicou duas aprovações formais.

1. Aprovou a matriz de compatibilidade do Gate 05.2, resolvendo a pendência P-02.
2. Aprovou o encerramento do Gate 05, considerando o parecer da auditoria 05.10 e suas ressalvas não impeditivas.

**Gate 05 concluído e aprovado.** O Gate 06 é a próxima etapa e ainda não foi iniciado. As aprovações se limitam ao ambiente de desenvolvimento. Permanecem pendentes a decisão de autenticação da ADR-004, a hospedagem, o armazenamento de mídia, as funcionalidades planejadas e a comprovação integral da conformidade com o enunciado da EBAC.

### Gate 06.0

Em 28/12/2026, o responsável aprovou o token nativo do DRF como mecanismo exclusivo da API. A [ADR-004](../adr/ADR-004-auth-pendente.md) registra a decisão D-15, os limites do token e a política de revogação. A persistência no cliente continua aberta.

### Gate 06.1

Em 28/12/2026, entre 19h58 e 20h03 (UTC−03), no Windows, base local `e9138eb` com alterações ainda sem commit. Django 5.2.20, DRF 3.18.3 e PostgreSQL 17.12. O [contrato REST](../arquitetura/API_REST.md) documenta as entradas, as respostas e as permissões.

#### Migrações

`docker compose ps` mostrou o serviço saudável. O identificador de pg_control_system() consultado via psql no contêiner coincidiu com o obtido pelo Django no eco_dev em 127.0.0.1:55432. A base test_eco_dev preservada em 05.10 tinha 19 migrações e nenhum usuário. O plano de desenvolvimento continha só as quatro operações de avanço do app authtoken. Não houve alteração em accounts.User, accounts.0001_initial ou nos lockfiles.

Em backend, `poetry run python -u -` executou as verificações com MigrationExecutor, conferência da identidade do servidor e os comandos administrativos abaixo via django.core.management.call_command, em etapas separadas.

```python
call_command("migrate", plan=True)
call_command("migrate", "authtoken", interactive=False)
call_command("showmigrations", "authtoken", "accounts")
call_command("check", databases=["default"])
call_command("makemigrations", dry_run=True, check_changes=True, interactive=False)
call_command("migrate", check_unapplied=True)
call_command("test", keepdb=True, verbosity=2)
```

O DRF forneceu 0001_initial, 0002_auto_20160226_1747, 0003_tokenproxy e 0004_alter_tokenproxy_options. O PostgreSQL confirmou chave primária em key, unicidade de user_id e referência a accounts_user(id). O histórico ficou consistente, sem mudança de modelo ou migração pendente. A suíte aplicou as mesmas migrações no banco de testes. A consulta final por psql nos dois bancos encontrou 23 migrações, zero usuários e zero tokens em cada um.

#### Qualidade e segurança

- `poetry check --lock` retornou All set! e `poetry run ruff check .` passou. `poetry run ruff format --check .` confirmou 16 arquivos formatados. O check Django passou sem problemas.
- Primeira execução com 22 testes aprovados. Após acrescentar verificações de logs e métodos HTTP, a suíte completa passou com **24 testes em 16,188 s**, incluindo 12 testes anteriores do modelo e 12 de API em [test_api.py](../../backend/apps/accounts/test_api.py). O banco de testes foi preservado.
- TC-01 e TC-02 na API local cobrem cadastro, hash, rejeição de dados inválidos e duplicados, login por username e e-mail, mensagens uniformes de erro, token compartilhado, conta inativa, acesso ao perfil e revogação. Sessão isolada, Bearer e token inválido não deram acesso. Após logout, a chave anterior recebeu 401 e um novo login emitiu outra.
- TC-16, TC-17 e TC-21 têm cobertura parcial. Foram verificadas as chaves JSON permitidas, a ausência de senha e hash nas respostas, no-store, os métodos de acesso e a ausência dos valores de teste nas mensagens de aviso capturadas de django.request. Não foram auditados os logs de infraestrutura, HTTPS de produção, cliente React ou integração externa.

### Gate 06.2

Em 29/12/2026, entre 20h15 e 20h19 (UTC−03), no Windows, o SHA local e a main no GitHub coincidiam no [checkpoint de 06.1](https://github.com/razag1/eco-social/commit/a0f8dbb995847ede00f5b0c42b690baf81df87e8). A implementação de BK-008 foi verificada localmente. O [contrato da troca de senha](../arquitetura/API_REST.md#troca-de-senha) cobre RF-05, RN-04, RN-08 e RN-43.

- O Docker Desktop estava parado. Após `docker desktop start --detach` e `docker compose start --wait db`, o contêiner existente ficou saudável. Via psql e Django, a identidade do PostgreSQL 17.12 foi conferida em 127.0.0.1:55432. O banco de desenvolvimento era eco_dev. A suíte usou test_eco_dev com preservação dos dados entre execuções.
- Em backend, passaram `poetry check --lock`, `poetry run ruff check .` e `poetry run ruff format --check .` (17 arquivos). Via `poetry run python -u -`, MigrationExecutor verificou o histórico e o plano vazio. O check do banco passou sem problemas, makemigrations não detectou mudanças e migrate em modo de conferência não indicou pendências.
- Chamadas executadas após validar a conexão pelo Django:

```python
from django.core.management import call_command as run

run("check", databases=["default"])
run("makemigrations", dry_run=True, check_changes=True, interactive=False)
run("migrate", check_unapplied=True)
run("test", keepdb=True, verbosity=2)
```

**37 testes passaram em 27,263 s**. A suíte soma 24 testes anteriores e [13 novos testes de troca de senha](../../backend/apps/accounts/test_change_password.py). Ao término, os dois bancos mantinham 23 migrações e nenhum usuário ou token residual.

TC-05 passou no nível da API. O sucesso retornou 204 sem conteúdo e invalidou a chave. A senha antiga deixou de autenticar e a nova permitiu obter outra chave. As falhas de validação preservaram o hash e o token. Os testes compararam os demais campos do titular, inclusive a referência de avatar, e verificaram a preservação de outra conta. Uma falha simulada na exclusão do token reverteu a troca. Outro teste simulou um login com o estado anterior à troca. Não foi executado teste de carga concorrente, de upload ou de interface React.

### Lote A

Em 30/12/2026, no Windows, base local a0f8dbb, PostgreSQL do Eco em Docker, banco test_eco_dev preservado. Escopo de BK-007 a BK-010 na API. O Gate 06 continua em andamento.

**Evidência humana anterior de 06.2.** O responsável relatou 37 testes aprovados, cadastro fictício, login, troca de senha com 204, rejeição do token e senha anteriores, novo login com outra chave, persistência após reiniciar o Django e preservação do perfil. Relatou também a exclusão da conta e a conferência dos tokens. Uma consulta sem credencial por indisponibilidade da variável PowerShell foi repetida com sucesso após login.

**Revisão direta das ressalvas.** Antes da correção, uma falha simulada na revogação expôs as duas senhas no 500 com DEBUG ativo. Após a correção, nenhuma das duas senhas, hash ou chave apareceu nessa resposta. Cadastro, login e alteração de senha têm regressões automatizadas de erro interno. A transação preservou senha e chave ao falhar a revogação.

A disputa com hash antigo usou duas conexões PostgreSQL e uma pausa controlada durante a autenticação. Antes, o login restaurou a senha antiga depois do 204. Após antecipar o bloqueio, pg_blocking_pids confirmou que a troca aguardou o login. Login 200, troca 204, somente a senha nova válida e nenhum token ativo ao final. O ensaio concorrente ocorreu separadamente da suíte, sem teste de carga.

**Comandos em backend**

```powershell
poetry check --lock
poetry run ruff check --no-cache .
poetry run ruff format --check --no-cache .
poetry run python -B manage.py check --database default
poetry run python -B manage.py makemigrations --check --dry-run
poetry run python -B manage.py migrate --check
poetry run python -B manage.py test --keepdb -v 1
```

Poetry e lint passaram. Ruff confirmou 19 arquivos formatados. Django sem problemas, alterações de modelo ou migrações pendentes. 46 testes passaram em 28,418 s. As três respostas 500 induzidas nos testes de regressão foram esperadas.

**Aceite na API local.** Em ensaio adicional com APIClient e uma única conta sintética, cadastro 201, login e GET 200, nome e bio em PATCH separados 200, envio e substituição da foto 200. Um segundo processo Django recuperou a imagem do diretório temporário compartilhado com HTTP 200. Troca de senha 204, token e senha antigos rejeitados com 401, novo login 200 e perfil preservado. Remoção da foto e logout 204, GET posterior 401. Após limpeza, zero usuários e tokens no banco de teste.

TC-01 a TC-05 cobertos na API local. A interface e o armazenamento persistente no deploy não foram testados. EB-02 permanece parcial. O fornecedor de mídia e o tratamento operacional de arquivos órfãos seguem pendentes.

### Lote B

30/12/2026, Windows, Django 5.2.20, PostgreSQL 17.12 em Docker. Antes das alterações, árvore limpa e main local, origin/main e GitHub no [checkpoint publicado do Lote A](https://github.com/razag1/eco-social/commit/a11eca89c2c6f4446fe912ee5e1810fc23686865). Escopo BK-011 a BK-017, com verificações de BK-029. Os testes HTTP abaixo usam APIClient do DRF, sem navegador.

**Migrações.** O banco eco_dev do serviço db em 127.0.0.1:55432 e a conexão Django coincidiram em banco, usuário e identificador de cluster 7724475651935494178. Antes da aplicação, MigrationExecutor confirmou o histórico e um plano de três migrações contendo apenas CreateModel. A inspeção de sqlmigrate e a execução de migrate foram feitas por call_command. Aplicadas posts.0001_initial, interactions.0001_initial e relationships.0001_initial. O histórico passou de 23 para 26. Nas quatro tabelas novas, pg_constraint confirmou 4 PK, 7 FK, 3 checks e 2 constraints únicas validadas. pg_indexes mostrou 11 índices. Nenhuma tabela de feed.

**Comandos em backend**

```powershell
poetry run python -B manage.py makemigrations relationships posts interactions
poetry run python -B manage.py test apps.relationships apps.posts apps.interactions apps.feed --keepdb -v 1
poetry check --lock
poetry run ruff check --no-cache .
poetry run ruff format --check --no-cache .
poetry run python -B manage.py check --database default
poetry run python -B manage.py makemigrations --check --dry-run
poetry run python -B manage.py migrate --check
poetry run python -B manage.py test --keepdb -v 1
```

O primeiro lint indicou DJ008 em quatro modelos. Adicionado `__str__` com identificadores. Na verificação final, Poetry e Ruff passaram, 42 arquivos formatados, system check sem problemas, sem mudanças de modelo ou migrações pendentes. Suíte social com 24 testes em 1,969 s. Suíte completa com 70 testes em 30,732 s, OK no test_eco_dev preservado. Os três 500 induzidos em contas são regressões de segurança do Lote A.

**TC-06 a TC-15.** Testados vínculos idempotentes e unilaterais, bloqueio de autorrelacionamento, listas, CRUD, autoria pelo token, likes e comentários. No teste de TC-15 o dono da publicação recebeu 403 ao editar comentário alheio e 204 ao apagá-lo. A contagem caiu de 1 para 0. Terceiro sem permissão recebeu 403 nas duas operações. As permissões de exclusão de post e comentário foram testadas separadamente. A cascata pelo ORM manteve intactos os dados de outra publicação. As 16 operações sociais retornaram 401 sem token.

**Feed e consultas.** O titular viu o histórico do seguido sem incluir posts próprios ou de terceiro mais recente. Unfollow removeu o autor inclusive na continuação de uma página. Com 45 posts de horário idêntico, houve 20, 20 e 5 resultados na ordem exata esperada mesmo com inserção entre páginas. Também testados retorno, exclusão do registro limítrofe e cursor de outra conta ou rota. assertNumQueries mediu 2 consultas na página de feed e 3 nas páginas de seguidores, posts de perfil e comentários, incluindo autenticação.

**Concorrência fora da suíte.** Duas conexões PostgreSQL distintas executaram PUT no mesmo vínculo. A primeira transação foi mantida aberta até pg_blocking_pids confirmar a espera da segunda. Follow e Like tiveram cada um 204 e 204 e uma única linha persistida. Dados sintéticos removidos no banco de teste. Sem ensaio de carga.

**Limites.** TC-16 e TC-17 foram avaliados para o escopo local. Interface, acesso externo e entrega online permanecem pendentes. A paginação consulta o estado atual a cada pedido. Exclusão de conta, denúncias e moderação avançada não fazem parte deste lote.
