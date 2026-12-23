# Gate 05 — Auditoria e preparação do ambiente Windows

**Status real:** 05.1 iniciado, sem saída de diagnóstico recebida nesta conversa. **Nenhuma instalação aqui foi comprovada.** Este documento não deve ser interpretado como guia de execução validado no computador do estudante.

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

## Estrutura de código alvo (a criar, não existe neste pacote)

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

## Smoke tests futuros (somente depois de existir código)

1. `python manage.py check` — Django carrega e está configurado.
2. Criar e aplicar migrações, confirmar `User` customizado na primeira migração.
3. Conectar PostgreSQL, inserir/consultar registro de teste, sem derramar dados reais.
4. Inicializar React via script efetivamente presente em `package.json` e verificar build.
5. Lint e suíte mínima passando; registrar comandos **reais** e saídas.

## Critério de saída do Gate 05

Sistema reprodutível com instruções comprovadas, banco e apps inicializados, verificação de dependências, testes mínimos e conformidade acadêmica revisada. **Não considerar concluído por possuir somente este roteiro.**
