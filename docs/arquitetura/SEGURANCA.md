# Segurança, privacidade e autorização

O Lote A cobre autenticação, senha, perfil e foto na API. Os controles de produção e das funções sociais permanecem planejados.

## Autenticação

- A [ADR-004](../adr/ADR-004-auth-pendente.md) estabelece TokenAuthentication como único autenticador DRF e IsAuthenticated como padrão. Só cadastro e login têm AllowAny. A sessão do admin continua separada e sujeita à proteção CSRF do Django.
- O gerenciador de User aplica os validadores e o hash do Django. A API recebe a senha apenas para escrita. O perfil do titular expõe somente os seis campos do [contrato](API_REST.md). Login por username ou e-mail usa a mesma mensagem para credenciais incorretas e contas inativas.
- Use HTTPS em produção e envie a chave no cabeçalho Authorization. Respostas usam no-store. O token não expira automaticamente. Um login bem-sucedido reutiliza a chave. Logout remove a chave do servidor para todos os clientes.
- Restrinja acesso à tabela de tokens, ao admin e a backups. Nunca registre Authorization, senha, corpo de login ou chave em logs. Antes do deploy, verificar a ocultação de dados sensíveis em proxies e monitoramento, desativar DEBUG e definir limites de tentativas.
- Não há persistência de credenciais implementada no React. localStorage não foi aprovado. Mitigar XSS e definir CORS antes da integração.

## Alteração independente de senha

O token determina o titular. Uma transação bloqueia a linha do usuário ativo e reconfirma a chave. O Django verifica a senha atual com `check_password` sem regravar o hash durante a validação. A confirmação deve ser idêntica e a nova senha deve diferir da atual. A aplicação usa `validate_password` com o titular, `set_password` e grava apenas o campo password.

A remoção do token faz parte da mesma transação. Se a revogação falhar, a gravação da senha é desfeita. A troca concluída exige novo login em todos os dispositivos. O login bloqueia a conta antes de autenticar, inclusive durante a atualização automática de hashes antigos. Confere o hash persistido e a conta ativa antes de obter o token na mesma transação. Não registrar o corpo da requisição.

Exceções inesperadas tratadas pelo DRF retornam 500 com mensagem genérica mesmo em depuração. O tratamento registra a classe da exceção sem incluir a mensagem, o corpo ou as credenciais. Falhas externas ao DRF e logs de infraestrutura precisam de verificação antes do deploy.

## Controle de acesso: exemplos críticos

```text
Pode_apagar_comentario(usuario, comentario):
    usuario autenticado
    E (
         usuario.id == comentario.author_id
         OU usuario.id == comentario.post.author_id
         OU usuario possui papel de moderador autorizado
      )
```

Exibir opções apenas a usuários autorizados melhora UX; verificação **sempre no back-end** impede chamadas maliciosas diretamente à API.

## Ameaças e mitigação

| Ameaça | Medida planejada | Teste |
| --- | --- | --- |
| Bypass de autorização (IDOR) | Permissões por objeto em DRF e filtros | TC-12/15 |
| Credenciais fracas | Validadores Django, hash, limitação de login | TC-02 |
| SQL Injection | ORM com consultas parametrizadas | TC-16 |
| XSS | React escapando conteúdo textual; sem HTML arbitrário no post | TC-18 |
| CSRF | Política de cookies/CSRF se sessão | TC-19 |
| CORS permissivo | Origens explícitas após definir topologia | TC-20 |
| Upload malicioso | Tamanho, MIME e decodificação de imagem, armazenar fora da execução | TC-04 |
| Dados sensíveis em log/resposta | Filtragem, DEBUG desligado em produção | TC-21 |
| Spam/abuso | Throttling e moderação | TC-22 |
| Segredos publicados | `.env` fora do Git e secret scanning | TC-23 |

## Foto de perfil

As escritas do perfil e da foto bloqueiam o titular e reconferem o token. A API recodifica os pixels em até 512 × 512, com nome aleatório. A substituição e a remoção agendam a exclusão anterior após o commit. Se a gravação no banco falhar, a API tenta remover o arquivo recém-gravado. O armazenamento é independente do PostgreSQL. Falhas na exclusão ou interrupções podem deixar órfãos.

Permitidos JPEG, PNG e WebP até 2 MB; verificar o **conteúdo real**, não confiar somente na extensão/`Content-Type`; redimensionar quando adequado e remover arquivos órfãos. Django recomenda precauções específicas para upload: https://docs.djangoproject.com/en/5.2/topics/security/ .

## Privacidade e moderação

- E-mail, hash de senha e dados operacionais internos não devem ser expostos pela API pública.
- Exclusão de conta requer confirmação e senha atual; dados associados e avatar removidos conforme Gate 03.
- `Report` recebe denúncia de post **ou** comentário; só administração autorizada faz revisão.
- Política pública, retenção, canais de contato, tratamento de denúncias e responsabilidades legais precisam ser definidos antes de disponibilização pública ampla. **Não declarar adequação integral à LGPD sem avaliação específica**.

## Deploy

- `DEBUG=False`, HTTPS, `ALLOWED_HOSTS`, hosts confiáveis CSRF e proteção de cookies.
- Banco e storage não devem aceitar acessos não autorizados.
- Backups, restauração e controle de migrações precisam de procedimentos testados.
- Material do curso mostra automação por webhook; **não copiar um endpoint de deploy sem autenticação/assinatura e controle de privilégios**. GitHub recomenda validar assinatura do webhook: https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks .

## Pendências

Topologia de domínio e tratamento da chave pelo cliente, parâmetros de throttling, política de retenção, categorias de denúncia e provedores reais. Tudo isso exige decisão explícita e teste.
