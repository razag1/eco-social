# Gate 05 — Auditoria e preparação do ambiente Windows

O [registro de 28/12/2026](../qualidade/REGISTRO_DE_EVIDENCIAS.md#gate-0510) reúne as versões, os resultados e as aprovações formais da matriz de 05.2 e do encerramento do Gate 05. Use PowerShell 7 no Windows com Docker Desktop iniciado, Python 3.14, Poetry 2.5, Node.js 24 e npm 11.

## Desenvolvimento local

O projeto Compose `eco-social-dev` usa a imagem oficial `postgres:17-alpine`, volume `eco-social-dev_pgdata` e rede própria. Só a interface local publica a porta 55432. A conta de inicialização `eco_dev` tem privilégios administrativos no contêiner exclusivo de desenvolvimento. Não reutilize essa configuração em produção.

Parta da raiz. Este exemplo gera os campos de .env.example com chaves independentes. O modo x protege um arquivo existente. Se já houver .env, pule a geração e preserve os valores locais. Use uma variável por linha sem aspas. O ambiente do processo tem prioridade.

```powershell
Set-Location backend
poetry install
@'
from secrets import token_urlsafe
from pathlib import Path
with Path('../.env').open('x', encoding='utf-8') as f:
    f.write(f'DJANGO_SECRET_KEY={token_urlsafe(64)}\nDJANGO_DEBUG=1\nECO_DB_PORT=55432\nECO_DB_PASSWORD={token_urlsafe(48)}\n')
'@ | poetry run python -
Set-Location ..
```

DJANGO_SECRET_KEY e ECO_DB_PASSWORD são obrigatórias. DJANGO_DEBUG=1 habilita depuração local. ECO_DB_PORT pode ser alterada para uma porta livre antes da primeira inicialização. Alterar o arquivo não muda a senha de um volume existente. Nunca versione .env ou ambientes virtuais.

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

Confirme que o contêiner pertence ao Eco, está saudável e que as consultas mostram o mesmo identificador, banco e usuário eco_dev. Se houver divergência, interrompa antes de migrar. Com o destino confirmado, execute em backend. O banco test_eco_dev foi preservado em 05.10. Use --keepdb somente após confirmar que esse banco é exclusivo da suíte do Eco.

```powershell
poetry run python manage.py makemigrations --check --dry-run
poetry run python manage.py migrate --plan
poetry run python manage.py migrate
poetry run python manage.py migrate --check
poetry run python manage.py showmigrations
poetry run python manage.py test apps.accounts --keepdb --verbosity 2
```

O Gate 06.1 requer as quatro migrações fornecidas por `rest_framework.authtoken`. Elas fazem parte do comando migrate acima. Para a suíte completa, use `poetry run python manage.py test --keepdb` após a conferência do destino.

## Instalação do front-end

Em outro PowerShell na raiz, execute em cópia nova. O npm ci reinstala as dependências em node_modules a partir do lockfile. Para iniciar um ambiente já instalado, use apenas o comando dev dentro de frontend.

```powershell
Set-Location frontend
npm.cmd ci
npm.cmd run dev -- --host 127.0.0.1 --port 5180 --strictPort
```

Abra http://127.0.0.1:5180/ e confira a marca e o slogan. Troque a porta se necessário.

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
poetry run python manage.py test apps.accounts --keepdb --verbosity 2
```

O Ruff usa Python 3.14, regras E4, E7, E9, F, I e DJ e exclui as migrações geradas. Para aplicar formatação, use `poetry run ruff format .`.

Em `frontend/`, use `npm ci` em uma cópia nova. Para desenvolver, use `npm.cmd run dev`. O Oxlint verifica o código. O Prettier usa aspas simples e dispensa ponto e vírgula quando possível. O comando `npm.cmd run format` aplica o estilo e ignora dist, coverage e package-lock.json.

```powershell
npm.cmd run typecheck
npm.cmd run lint
npm.cmd run format:check
npm.cmd test
npm.cmd run build
```

## Critério de saída do Gate 05

Sistema reprodutível com instruções comprovadas, banco e apps inicializados, verificação de dependências, testes mínimos e conformidade acadêmica revisada. **Não considerar concluído por possuir somente este roteiro.**

## Mídia do Lote A

Com `DJANGO_DEBUG=1`, o desenvolvimento usa `backend/media/avatars/` (ignorado pelo Git). O Django local serve a foto pelo caminho público `/media/`. Use fotos de teste. O campo `avatar` devolve a URL ou null.

Para sair do desenvolvimento, desative a depuração e configure `ECO_MEDIA_ROOT` com o caminho absoluto de um volume persistente ou `ECO_MEDIA_BACKEND` com a classe de armazenamento Django instalada e configurada. Sem uma dessas escolhas o filesystem padrão é recusado fora da depuração. `ECO_MEDIA_URL` permite definir a base pública com barra final. O servidor de mídia ou provedor deve servir os arquivos em produção. Essas variáveis podem vir do ambiente ou do .env local. Fornecedor, persistência após redeploy e limpeza de órfãos ainda precisam de validação.
