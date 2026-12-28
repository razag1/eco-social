# Índice técnico

| Documento | Propósito |
| --- | --- |
| [Enunciado fornecido](ebac/ENUNCIADO_FORNECIDO.md) | Texto de referência para requisitos obrigatórios |
| [Fontes e limites](ebac/FONTES_E_LIMITES.md) | Comprovação disponível e o que não foi verificado |
| [Matriz EBAC](ebac/CONFORMIDADE.md) | Rastreamento requisito → regra → tela/API → teste |
| [Relatório de auditoria](ebac/RELATORIO_DE_AUDITORIA.md) | Resultado e limitações do confronto com as fontes |
| [Visão e escopo](produto/VISAO_E_ESCOPO.md) | Objetivo, v1.0 e fora de escopo |
| [Requisitos](produto/REQUISITOS.md) | Funcionalidades e critérios de aceitação |
| [Regras de negócio](produto/REGRAS_DE_NEGOCIO.md) | Política operacional e permissões |
| [Arquitetura](arquitetura/VISAO_GERAL.md) | Módulos e integrações |
| [Modelo de dados](arquitetura/MODELO_DE_DADOS.md) | Entidades e restrições |
| [Contrato de API](arquitetura/API_REST.md) | Endpoints **propostos**, autorização e erros |
| [Segurança](arquitetura/SEGURANCA.md) | Proteção de dados, acesso e uploads |
| [Design system](interface/DESIGN_SYSTEM.md) | Identidade, responsividade e componentes |
| [Telas e fluxos](interface/TELAS_E_FLUXOS.md) | Mapa UI e jornadas aprovadas |
| [Estados e acessibilidade](interface/ESTADOS_E_ACESSIBILIDADE.md) | Critérios WCAG e feedbacks |
| [Plano de testes](qualidade/PLANO_DE_TESTES.md) | Cenários, evidências e estratégia |
| [Critérios de entrega](qualidade/CRITERIOS_DE_ACEITE.md) | DoD e requisitos de liberação |
| [Ambiente](operacao/AMBIENTE.md) | Instalação e verificações no Windows |
| [Registro de evidências](qualidade/REGISTRO_DE_EVIDENCIAS.md#gate-0510) | Checklist do Gate 05, compatibilidade, comandos e resultados |
| [Deploy](operacao/ENTREGA_E_DEPLOY.md) | Infraestrutura e validação online |
| [Manual de uso](operacao/MANUAL_USUARIO.md) | Fluxos de uso planejados; completar com aplicação real |
| [Backlog](planejamento/BACKLOG.md) | Tarefas com dependências e critérios de aceite |
| [Decisões e pendências](planejamento/DECISOES_E_PENDENCIAS.md) | Fatos, hipóteses e itens abertos |
| [ADRs](adr/) | Histórico de escolhas arquiteturais |

## Convenções de identificação

- `EB-xx`: requisito literal do enunciado.
- `RF-xx`: requisito funcional do Eco.
- `RN-xx`: regra de negócio do Eco.
- `RT-xx`: requisito técnico/de entrega.
- `UI-xx`: tela ou fluxo de interface.
- `TC-xx`: caso de teste planejado.
- `BK-xxx`: item de backlog.

**Estados permitidos:** `aprovado (especificação)`, `proposto`, `pendente`, `implementado (evidenciado)`, `validado (testado)`. Nunca usar `conforme` como sinônimo de código funcionando.
