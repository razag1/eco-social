# ADR-006 — Feed sob demanda

- **Status:** aprovado (Gates 01–03)
- **Contexto:** o enunciado exige postagens **apenas das pessoas seguidas**.
- **Decisão:** consultar `Follow` e `Post` diretamente, sem tabela de feed; ordenar `created_at DESC, id DESC`; até 20 itens por página.
- **Consequências:** consulta otimizada, paginação por cursor, invalidação do cache de feed quando follow muda, testes contra mistura de autores.
