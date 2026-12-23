# ADR-004 — Autenticação (decisão definitiva pendente)

- **Status:** proposta inicial; **não encerrada**
- **Contexto:** no Gate 02, SessionAuthentication foi proposta, ressalvada necessidade de confirmar requisitos e topologia. No percurso do curso houve prática com token no Bookstore; esse histórico não impõe token no Eco.
- **Alternativas:** cookie de sessão + CSRF; token com plano robusto de emissão, armazenamento e revogação.
- **Critérios de decisão:** segurança no navegador, integração React/Django, deploy, CSRF/CORS, logout, testes e correspondência às aulas disponíveis.
- **Saída obrigatória antes de implementação de login:** escolher abordagem, documentar fluxo, ameaças, provas de teste e implicações de hospedagem.
