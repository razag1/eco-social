# ADR-005 — Mídia da v1.0

- **Status:** aprovado em escopo; fornecedor pendente
- **Decisão:** armazenar apenas **fotos de perfil** fora do banco e fora do filesystem efêmero do serviço; manter referência no `User`. Sem imagem em postagem v1.0.
- **Limites planejados:** JPEG/PNG/WebP, até 2 MB, processamento seguro e avatar padrão.
- **Consequências:** integração storage, exclusão/substituição e testes de upload obrigatórios.
- **Fornecedor:** Cloudinary foi sugerido, mas **não confirmado como configuração final nem garantido gratuito**.
