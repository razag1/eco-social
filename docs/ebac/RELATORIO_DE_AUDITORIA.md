# Auditoria do ambiente e do enunciado — 28/12/2026

**Parecer técnico aprovado com ressalvas.** Em 28/12/2026, o responsável pelo projeto aprovou a matriz de compatibilidade de 05.2 e o encerramento do Gate 05. As ressalvas técnicas de 05.10 permanecem registradas e não impedem o encerramento. O Gate 06 é a próxima etapa. O [checklist das dez etapas](../qualidade/REGISTRO_DE_EVIDENCIAS.md#gate-0510) contém versões, comandos, medições e capturas.

## Escopo verificado

O [commit publicado d507f94](https://github.com/razag1/eco-social/commit/d507f9474f1823af8a14611bad5632e72e07bdb9) inclui as etapas 05.8 e 05.9. A árvore estava limpa no início. A instalação isolada dos dois projetos a partir dos lockfiles funcionou. O PostgreSQL local estava saudável, com 19 migrações aplicadas. Passaram 12 testes Django, dois Vitest, lint, formatação, TypeScript e build. A tela inicial respondeu HTTP 200 e respeitou a preferência de cor do sistema em emulação.

O README e o guia de deploy indicavam que a publicação estava pendente. A auditoria corrigiu esse estado e separou as funções previstas das disponíveis. O guia de ambiente agora explica como gerar as variáveis em uma cópia nova e preservar o banco de testes. O [registro de encerramento](../qualidade/REGISTRO_DE_EVIDENCIAS.md#encerramento-formal-do-gate-05) documenta as duas aprovações.

## Confronto com a EBAC na data do Gate 05.10

A referência normativa é o [enunciado fornecido](ENUNCIADO_FORNECIDO.md). A [matriz EBAC](CONFORMIDADE.md) detalha as obrigações e os testes associados.

| Requisitos | Evidência e lacuna |
| --- | --- |
| EB-01 e EB-02 | O modelo valida identidade, senha e avatar. Faltam os fluxos de cadastro, login e edição independente de foto, nome e senha. O envio de foto é facultativo para a pessoa usuária. |
| EB-03 a EB-06 | Faltam relacionamentos, listas, feed exclusivo de seguidos, CRUD de postagens, curtidas e comentários. A introdução do enunciado exige o CRUD. |
| EB-07 e EB-08 | Código publicado no GitHub. Faltam deploy acessível, link público e instruções de uso da aplicação final. A consulta autenticada ao GitHub não demonstra acesso anônimo. |
| EB-09 | Django e DRF estão instalados. Falta testar endpoints REST reais. |
| EB-10 | Banco PostgreSQL validado para User. Persistência das demais entidades depende do desenvolvimento. |
| EB-11 | React é uma opção permitida. A tela inicial foi testada. As jornadas de uso permanecem pendentes. |

PostgreSQL, Docker, TypeScript, ferramentas de qualidade, temas, busca e a permissão especial do autor da publicação para excluir comentários são escolhas do Eco. O PDF de Continuous Delivery ilustra uma aula. Não estabelece provedor obrigatório nem substitui a rubrica integral. Consulte [fontes e limites](FONTES_E_LIMITES.md). Não houve validação acadêmica nem entrega do produto.

## Próximas decisões e riscos

- Manter as descrições dos próximos commits em português.
- Atualização após a auditoria de ambiente. A [ADR-004](../adr/ADR-004-auth-pendente.md) resolveu a autenticação em 06.0. A [matriz atual](CONFORMIDADE.md) registra os testes de API de 06.1. CORS e integração com o navegador seguem pendentes.
- Restringir DEBUG e o usuário administrativo do contêiner ao desenvolvimento. O banco test_eco_dev permanece disponível exclusivamente para a suíte.
- Revisar a divulgação do e-mail de autoria do pacote. A inspeção dos três commits não substitui verificação contínua de segredos.
- Planejar armazenamento persistente de fotos, hospedagem, privacidade, custos, backups, acessibilidade e testes de integração. A auditoria não testou produção nem restauração de backup.
