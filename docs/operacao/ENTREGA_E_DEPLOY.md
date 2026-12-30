# Implantação, operação e entrega acadêmica

O [repositório GitHub](https://github.com/razag1/eco-social) foi confirmado na auditoria 05.10. Os fornecedores foram escolhidos para planejamento. O provisionamento dos serviços de produção, a integração e a URL pública continuam pendentes.

## Exigências EBAC: obrigatórias

1. Aplicação hospedada, acessível online.
2. Código-fonte no GitHub.
3. Instruções claras de uso no repositório.
4. Link do deploy na entrega.

O enunciado **não** exige PythonAnywhere ou Vercel especificamente.

## Infraestrutura escolhida para planejamento

O responsável aprovou [D-16 a D-21](../planejamento/DECISOES_E_PENDENCIAS.md#hospedagem-e-versionamento) em **30/12/2026**. O orçamento de hospedagem é de **R$ 0**, sem exceções. As escolhas são do projeto Eco.

| Camada | Escolha aprovada | Verificação pendente |
| --- | --- | --- |
| Front-end React | Render Static Site Free | Cotas de build e tráfego, rotas e URL gratuita |
| Back-end Django | Render Web Service Free | Compatibilidade com Python, limites de execução, suspensão e URL gratuita |
| PostgreSQL | Neon Free | Conexão, limites de uso, persistência, retenção e recuperação |
| Avatares | Cloudinary Free | Cotas de mídia, persistência e exclusão conforme a [ADR-005](../adr/ADR-005-media.md) |
| Versionamento | GitHub gratuito | Manter o repositório existente dentro dos limites gratuitos |

Antes de provisionar e novamente antes do deploy, conferir as cotas, as condições vigentes e o tratamento de excedentes. Se houver risco de cobrança, interromper a implantação e registrar o impedimento. Não contratar serviços pagos, habilitar upgrades automáticos ou usar testes gratuitos com cobrança posterior. Respeitar os limites de consumo e aceitar indisponibilidade temporária quando forem atingidos.

Usar as URLs gratuitas fornecidas pelos serviços. Manter segredos exclusivamente no servidor, fora do repositório e do código distribuído ao navegador. Não armazenar PostgreSQL nem avatares no disco efêmero do Render.

## Conteúdo didático disponível

O PDF recebido `Full Stack Python M23 Projeto Final.pptx(1).pdf` aborda **Bookstore** no PythonAnywhere, instalação via Poetry, branch/pull request, atualização do GitHub Actions e automação por webhook (págs. 3–7, 31–40). É material de **referência**, não obrigação expressa do enunciado de rede social.

Se for utilizar webhook, validar a assinatura e evitar endpoints que executem comandos administrativos sem autenticação. Recomendações oficiais: https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks .

## Checklist de deploy

- [x] Fornecedores selecionados e decisões registradas em 30/12/2026.
- [ ] Verificar e registrar cotas e termos atuais, ausência de upgrades automáticos e de cobranças por excedentes ou após testes.
- [ ] Provisionar e integrar os serviços gratuitos aprovados.
- [ ] Separar ambientes local e produção.
- [ ] Variáveis secretas configuradas somente em secret store do fornecedor.
- [ ] `DEBUG=False`; HTTPS, hosts permitidos, CSRF/CORS conforme domínio real.
- [ ] Banco persistente, migrações aplicadas e plano de rollback/backup.
- [ ] Storage de avatar persistente e política de exclusão testada.
- [ ] Estáticos do front-end disponíveis, API acessível por origem autorizada.
- [ ] Rate limit e logging sem segredos.
- [ ] Smoke tests em produção com conta de teste (remover após).
- [ ] Registrar URL e disponibilidade por acesso externo.

## Conteúdo mínimo do README na entrega **real**

- O que é Eco e funcionalidades atuais (sem incluir funções pendentes).
- Versões instaladas efetivas, pré-requisitos e setup testado.
- Configuração de variáveis via `.env.example`, sem segredos.
- Como iniciar back e front e executar migrações/testes.
- Como usar a plataforma e operar credenciais de demonstração, se seguras.
- Documentação da API real.
- Link público do deploy e link do GitHub.
- Limitações conhecidas e créditos/licenças aplicáveis.

## Gate final de entrega

Conferir **cada linha** de `docs/ebac/CONFORMIDADE.md`, coletar evidências de TC-01..TC-26, corrigir divergências, revisar na plataforma EBAC os critérios adicionais caso estejam disponíveis, e então entregar repositório + URL pública.
