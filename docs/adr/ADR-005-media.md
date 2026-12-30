# ADR-005 — Mídia da v1.0

**Decisão aprovada em 30/12/2026.** O responsável escolheu Cloudinary Free para os avatares da v1.0, conforme [D-16 e D-20](../planejamento/DECISOES_E_PENDENCIAS.md#hospedagem-e-versionamento). O serviço ainda não foi provisionado. A integração e a validação em produção permanecem abertas em P-06.

Apenas fotos de perfil serão armazenadas no Cloudinary. O campo de avatar em `User` guarda a referência. O armazenamento local fica restrito ao desenvolvimento. Não gravar avatares no banco ou no disco efêmero do Render. Publicações continuam exclusivamente textuais.

A API aceita JPEG, PNG e WebP de até 2 MB e processa a imagem antes da gravação. A interface deverá exibir o avatar padrão quando não houver foto.

Antes do deploy, conferir as cotas e condições vigentes do plano Free sob o limite de R$ 0. Manter as credenciais exclusivamente no servidor. Validar upload, substituição, remoção e persistência após nova implantação conforme o [plano de entrega](../operacao/ENTREGA_E_DEPLOY.md).
