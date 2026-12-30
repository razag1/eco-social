# ADR-004 — Autenticação por token nativo do DRF

**Aprovada pelo responsável em 28/12/2026 (Gate 06.0, BK-006).** Esta decisão substitui a proposta de sessão da etapa de planejamento. O nome histórico do arquivo mantém os links existentes.

## Decisão e justificativa

Usar exclusivamente `rest_framework.authentication.TokenAuthentication` na API. Registrar `rest_framework.authtoken` e usar `IsAuthenticated` por padrão, com acesso público ao cadastro e ao login. O Django Admin continua com sessão e proteção CSRF próprias. A API não usa JWT nem aceita uma sessão como credencial.

A solução faz parte do DRF instalado, permite revogação no servidor e segue a prática do Bookstore relatada pelo responsável. A EBAC exige cadastro e login seguros. A escolha do mecanismo é do Eco.

## Ciclo de vida adotado em 06.1

1. O cadastro cria a conta com o gerenciador do Django. O login valida username ou e-mail e senha e entrega a chave em JSON.
2. O cliente envia `Authorization: Token <chave>` nas requisições protegidas. HTTPS é obrigatório em produção. Nunca enviar a chave pela URL ou registrar senhas, cabeçalhos de autorização ou corpos de login em logs.
3. O modelo nativo guarda uma chave legível por conta, sem prazo de validade, refresh automático ou isolamento por dispositivo. Um login válido reutiliza a chave existente. Proteger o banco e seus backups como material sensível.
4. O logout exclui o token apresentado e invalida o acesso de todos os clientes que compartilhavam essa chave. O próximo login gera uma nova. Em caso de exposição, revogar a chave no servidor.
5. Em 06.2, a alteração bem-sucedida da senha revoga o token na mesma transação. Todos os clientes precisam autenticar-se novamente. Erros de validação preservam o token e a senha.

## Limites

Um token roubado permite acesso até a revogação. Scripts injetados por XSS podem ler credenciais disponíveis ao JavaScript. A persistência no React continua pendente. Não há aprovação para localStorage. Antes da integração, avaliar a duração em memória, a limpeza no logout e as origens CORS. Antes de publicação, validar HTTPS, filtragem de logs e limitação de tentativas.

Veja o [contrato HTTP](../arquitetura/API_REST.md) e o [plano de testes](../qualidade/PLANO_DE_TESTES.md).
