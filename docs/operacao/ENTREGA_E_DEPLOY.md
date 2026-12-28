# Implantação, operação e entrega acadêmica

O [repositório GitHub](https://github.com/razag1/eco-social) foi confirmado na auditoria 05.10. Hospedagem e URL pública da aplicação continuam pendentes.

## Exigências EBAC: obrigatórias

1. Aplicação hospedada, acessível online.
2. Código-fonte no GitHub.
3. Instruções claras de uso no repositório.
4. Link do deploy na entrega.

O enunciado **não** exige PythonAnywhere ou Vercel especificamente.

## Infraestrutura considerada

| Camada | Possibilidade discutida | Condição antes de escolher |
| --- | --- | --- |
| Front-end React | Vercel | Revisar uso permitido, franquias, configurações de origem/rotas |
| Back-end Django | Render ou PythonAnywhere | Validar restrições, suspensão, persistência, versão Python e custos |
| PostgreSQL | Neon ou alternativa | Validar retenção, tamanho, disponibilidade, backup, custos |
| Avatar | Cloudinary ou storage equivalente | Validar limites, remoção, segurança e persistência |

**R$ 0 é objetivo e não promessa.** Planos, preços, domínio, horas disponíveis e termos podem mudar. Revalidar antes de provisionar.

## Conteúdo didático disponível

O PDF recebido `Full Stack Python M23 Projeto Final.pptx(1).pdf` aborda **Bookstore** no PythonAnywhere, instalação via Poetry, branch/pull request, atualização do GitHub Actions e automação por webhook (págs. 3–7, 31–40). É material de **referência**, não obrigação expressa do enunciado de rede social.

Se for utilizar webhook, validar a assinatura e evitar endpoints que executem comandos administrativos sem autenticação. Recomendações oficiais: https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks .

## Checklist de deploy

- [ ] Provider selecionado, franquias/termos verificados e decisão registrada.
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
