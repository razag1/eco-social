# ADR-002 — PostgreSQL como banco relacional

- **Status:** aprovado (Gates 02–03)
- **Contexto:** o enunciado permite qualquer banco.
- **Decisão:** PostgreSQL para entidades `User`, `Follow`, `Post`, `Like`, `Comment`, `Report`.
- **Motivo:** relacionamentos, integridade referencial, transações e constraints.
- **Consequências:** necessidade de migrações consistentes; preparação do banco em ambiente local e hospedagem.
- **Alternativa válida academicamente:** SQLite, mas não é a tecnologia escolhida para o Eco.
