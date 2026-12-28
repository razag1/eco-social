# Gate 05 — Auditoria e preparação do ambiente Windows

**05.6 e 05.7 verificadas localmente em 28/12/2026.** Windows, Python 3.14.0, Poetry 2.5.2, Django 5.2.20, DRF 3.18.3, Pillow 13.0.0 e psycopg 3.3.11 com binários. Docker Engine 29.9.3 e Compose 5.7.0 executaram PostgreSQL 17.12.

## Desenvolvimento local

O projeto Compose `eco-social-dev` usa a imagem oficial `postgres:17-alpine`, volume `eco-social-dev_pgdata` e rede própria. Só a interface local publica a porta 55432. A conta de inicialização `eco_dev` tem privilégios administrativos no contêiner exclusivo de desenvolvimento. Não reutilize essa configuração em produção.

Em uma cópia nova, rode `poetry install` em backend. Copie `.env.example` para `.env` na raiz somente se ainda não existir. Preencha DJANGO_SECRET_KEY e ECO_DB_PASSWORD com valores aleatórios independentes, sem aspas. Use `secrets.token_urlsafe(64)` do Python para cada valor. O ambiente do processo tem prioridade. Preserve os segredos de instalações existentes. Alterar o arquivo não troca a senha de um volume já inicializado. Em caso de conflito, escolha outra porta livre em ECO_DB_PORT antes da primeira inicialização. Mantenha .env e .venv fora do Git.

Na raiz, execute em PowerShell.

```powershell
docker compose config --quiet
docker compose up -d --wait db
docker compose ps
docker compose exec -T db psql -U eco_dev -d eco_dev -c "SELECT current_database(), current_user, system_identifier FROM pg_control_system()"
Set-Location backend
poetry check --lock
poetry run python manage.py check --database default
poetry run python manage.py shell -c "from django.db import connection; c = connection.cursor(); c.execute('SELECT current_database(), current_user, system_identifier FROM pg_control_system()'); print(c.fetchone())"
```

Confirme que o contêiner pertence ao Eco, está saudável e que as consultas mostram o mesmo identificador, banco e usuário eco_dev. Se houver divergência, interrompa antes de migrar. Com o destino confirmado, execute em backend. O Django cria test_eco_dev temporariamente. Não autorize a substituição de um banco preexistente.

```powershell
poetry run python manage.py makemigrations --check --dry-run
poetry run python manage.py migrate --plan
poetry run python manage.py migrate
poetry run python manage.py migrate --check
poetry run python manage.py showmigrations
poetry run python manage.py test apps.accounts --verbosity 2
```

## Ferramentas a verificar

Windows, PowerShell, Python/launcher `py`, Poetry, Node.js, npm, Git, VS Code, Docker/Compose, WSL 2 e `psql` (o PostgreSQL local é opcional se o banco for executado em contêiner).

### Diagnóstico somente leitura (PowerShell)

```powershell
Write-Host '== Sistema =='
Get-CimInstance Win32_OperatingSystem | Select-Object Caption,Version,OSArchitecture

$checks = @(
  @{Name='Python'; Cmd='python'; Args=@('--version')},
  @{Name='Versoes Python'; Cmd='py'; Args=@('-0')},
  @{Name='Poetry'; Cmd='poetry'; Args=@('--version')},
  @{Name='Node'; Cmd='node'; Args=@('--version')},
  @{Name='npm'; Cmd='npm.cmd'; Args=@('--version')},
  @{Name='Git'; Cmd='git'; Args=@('--version')},
  @{Name='VS Code'; Cmd='code'; Args=@('--version')},
  @{Name='Docker'; Cmd='docker'; Args=@('--version')},
  @{Name='Docker Compose'; Cmd='docker'; Args=@('compose','version')},
  @{Name='psql'; Cmd='psql'; Args=@('--version')},
  @{Name='WSL'; Cmd='wsl'; Args=@('--status')}
)
foreach ($c in $checks) {
  $found = Get-Command $c.Cmd -ErrorAction SilentlyContinue
  if ($found) { Write-Host "`n== $($c.Name) =="; $params = $c.Args; & $c.Cmd @params 2>&1 | Select-Object -First 5 }
  else { Write-Host "`n== $($c.Name): NAO LOCALIZADO NO PATH ==" }
}
```

**Nota:** "não localizado" pode significar PATH incorreto, não software ausente. Não executar instalação cega.

## Decisões após coletar versões

- Python para o Eco: selecionar versão suportada por Django, DRF e dependências. Django 5.2 desde patch 5.2.8 aceita Python 3.14 segundo release notes, mas não há motivo para assumir a versão local: https://docs.djangoproject.com/en/5.2/releases/5.2/ .
- Definir lockfile Poetry e npm somente após criação efetiva de projetos.
- Isolar ambientes; **não** mexer no virtualenv do Bookstore.
- Conferir Docker/WSL. Executar PostgreSQL em contêiner apenas se ambiente suportar.
- Definir portas, diretórios e `.env.example` *conforme variáveis realmente consumidas pelo código*.
- Não registrar credenciais reais em documentação ou logs.

## Estrutura de código alvo

O back-end contém config e apps/accounts. O front-end contém src/app e src/styles. Os demais módulos abaixo serão criados conforme as funcionalidades.

```text
eco-social/
  backend/
    config/
    apps/{accounts,relationships,posts,interactions,feed,moderation}/
    tests/
    manage.py
    pyproject.toml
  frontend/
    src/{app,components,features,layouts,pages,services,styles}/
    package.json
  docs/
  .github/workflows/
  compose.yaml
  .env.example
  README.md
```

## Verificações do Gate 05

1. `poetry run python manage.py check` passou com o usuário personalizado.
2. A primeira migração de accounts criou User.
3. Conexão, constraints e testes passaram no PostgreSQL.
4. O servidor Vite e o build passaram na etapa 05.8.
5. Lint, formatação e testes mínimos passaram na etapa 05.9.

## Verificações locais de qualidade

Em `backend/`, use `poetry install` com o grupo dev padrão. Confira o banco pelo procedimento acima antes de executar a suíte.

```powershell
poetry check --lock
poetry run ruff check .
poetry run ruff format --check .
poetry run python manage.py test apps.accounts --verbosity 2
```

O Ruff usa Python 3.14, regras E4, E7, E9, F, I e DJ e exclui as migrações geradas. Para aplicar formatação, use `poetry run ruff format .`.

Em `frontend/`, use `npm ci` em uma cópia nova. Para desenvolver, use `npm run dev`. O Oxlint verifica o código. O Prettier usa aspas simples e dispensa ponto e vírgula quando possível. O comando `npm run format` aplica o estilo e ignora dist, coverage e package-lock.json.

```powershell
npm run typecheck
npm run lint
npm run format:check
npm test
npm run build
```

## Critério de saída do Gate 05

Sistema reprodutível com instruções comprovadas, banco e apps inicializados, verificação de dependências, testes mínimos e conformidade acadêmica revisada. **Não considerar concluído por possuir somente este roteiro.**
