# Relatório de auditoria documental — 16/12/2026

## Escopo e limites

Foi comparado o planejamento do Eco com (1) o enunciado de rede social fornecido nesta conversa, (2) o PDF `Full Stack Python M23 Projeto Final.pptx(1).pdf` de 42 páginas sobre Continuous Delivery no Bookstore e (3) o programa público EBAC. Este **não** é um parecer de conclusão acadêmica, não houve acesso a toda a plataforma de aulas/rubrica e não houve execução do produto.

## Resultado por obrigação do enunciado

| Obrigação | Cobertura nos documentos | Status |
| --- | --- | --- |
| Cadastro/login seguro | `accounts`, RF-01/02, UI-01/02, TC-01/02 | Planejada, não testada |
| Foto, nome e senha editáveis de modo independente | RF-03/04/05, RN-43/44, UI-07/08, TC-03/04/05 | Planejada, não testada |
| Seguir, seguidores/seguidos | `Follow`, RF-06/07, TC-06/07 | Planejada, não testada |
| Feed apenas de seguidos | RN-24..30, ADR-006, TC-08/09 | Planejada, não testada |
| CRUD de postagens | RF-09..12, UI-04/05, TC-10..12 | Planejada, não testada |
| Curtidas e comentários | `Like`, `Comment`, TC-13..15 | Planejada, não testada |
| Django/Python + REST | Arquitetura/contrato preliminar | Planejada, não testada |
| Banco de dados | PostgreSQL/DER | Planejada, não testada |
| Front-end permitido | React/TypeScript | Planejada, não testada |
| Deploy online | Checklist em `ENTREGA_E_DEPLOY.md` | **Não realizado** |
| GitHub/README/URL | Critérios de entrega | **Não realizado** |

## Constatações relevantes

1. A capacidade de editar a **foto de perfil é obrigatória**, mesmo sem imagens em publicações.
2. O parágrafo introdutório do exercício fala em **CRUD de postagens**, portanto não basta permitir apenas criar e ler.
3. O feed não pode misturar publicações de contas não seguidas. Posts próprios aparecem no perfil; a implementação não deve inseri-los automaticamente no feed.
4. Excluir comentários de terceiros pelo autor do post é **extra aprovado pelo estudante**, não exigência literal do enunciado.
5. A versão de `User` customizada deve ser definida antes da primeira migração, se implementada conforme planejado.
6. O PDF do curso ilustra deploy no PythonAnywhere e webhooks para o Bookstore; ele **não prova** que PythonAnywhere seja plataforma obrigatória para o Eco.
7. Fluxos React/UI planejados **não provam** acessibilidade nem conformidade funcional sem teste.

## Riscos e pendências antes da implementação

- [ ] Diagnóstico do Windows e versões das ferramentas.
- [ ] Autenticação final/CSRF/CORS e contrato de API.
- [ ] Fornecedor real de armazenamento de avatar e validação dos custos.
- [ ] Plano de retenção/moderação/privacidade para exposição pública.
- [ ] Rubrica oficial adicional ou orientações não presentes nos materiais recebidos.

## Parecer

**Aprovável como especificação de planejamento:** todos os itens do enunciado fornecido têm solução e testes futuros associados. **Não homologado como TCC entregue:** software, execução e artefatos acadêmicos finais ainda são pendentes.

Rastreabilidade detalhada: [`CONFORMIDADE.md`](CONFORMIDADE.md).
