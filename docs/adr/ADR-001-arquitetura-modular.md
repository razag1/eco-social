# ADR-001 — Monolito modular e front-end desacoplado

- **Status:** aprovado (Gate 02)
- **Contexto:** TCC permite monolito ou separação, exige Django REST.
- **Decisão:** um serviço Django com apps por domínio; React separado consumindo API; um monorepo.
- **Motivo:** separação de responsabilidades sem infraestrutura de microsserviços.
- **Consequências:** deployment de front/back pode ser separado; contratos REST claros e testes de integração necessários.
- **Alternativas consideradas:** Django templates monolítico (válido academicamente), microsserviços (desnecessários).
