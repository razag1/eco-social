# Segurança, privacidade e autorização

**Estado:** requisitos planejados, implementação pendente.

## Autenticação

- Login seguro, senhas hasheadas com infraestrutura do Django, validação de senha e autenticação antes de mutações.
- **Pendente de fechamento:** SessionAuthentication com cookies seguros (`HttpOnly`, `Secure`, `SameSite` conforme topologia) **versus** token. A escolha deve considerar hospedagem real, navegador, CSRF e conteúdo efetivamente aprendido no curso.
- Com sessões, **todos os métodos inseguros** (`POST`, `PUT`, `PATCH`, `DELETE`) precisam de proteção CSRF. Ver https://www.django-rest-framework.org/topics/ajax-csrf-cors/ .
- Não usar `localStorage` para guardar senhas/tokens sensíveis. Minimizar exposição a XSS.
- Logout efetivamente invalida a sessão/token conforme estratégia implementada.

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

Escolha final de autenticação e topologia de domínio, parâmetros de throttling, política de retenção, categorias de denúncia e provedores reais. Tudo isso exige decisão explícita e teste.
