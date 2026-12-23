# Enunciado de referência — fornecido pelo estudante

> Transcrição do enunciado apresentado na conversa. Esta é a base **normativa disponível** para a avaliação de conformidade. A rubrica da plataforma e outras aulas não foram fornecidas integralmente.

Você já se imaginou criando uma rede social do zero? Nesta atividade, o seu desafio é construir um clone funcional do Twitter, uma das plataformas mais influentes de microblog da atualidade. A ideia é desenvolver um espaço onde usuários possam compartilhar pensamentos, seguir outras pessoas, interagir com postagens e gerenciar seus perfis: tudo isso com base nos conceitos modernos de desenvolvimento web e boas práticas de API.

O objetivo é proporcionar uma experiência completa de criação de uma aplicação real, onde você irá aplicar conceitos de autenticação, integração entre usuários, CRUD de postagens e interações sociais, como curtidas e comentários. Você terá liberdade para construir o projeto de forma monolítica ou dividida entre front-end e back-end, respeitando a arquitetura REST para a API.

Essa é a sua chance de colocar em prática seus conhecimentos e mostrar que você está pronto para o mundo do desenvolvimento web!

## Requisitos do Projeto

Seu projeto deverá atender aos seguintes critérios:

- Sistema de Autenticação e Criação de Conta
  - O sistema deve permitir que novos usuários se cadastrem e façam login com segurança.
- Configuração de Perfil
  - O usuário pode alterar sua foto de perfil, nome e senha. Nenhuma alteração deve ser obrigatória para o usuário, ele pode ter a liberdade de escolher o que deseja alterar.
- Sistema de Seguir e Feed de Notícias
  - Possibilidade de seguir outros usuários e ver sua lista de seguidos e seguidores.
  - O feed de notícias deve exibir postagens apenas das pessoas seguidas.
- Interações nas Postagens
  - As postagens podem receber curtidas e comentários de outros usuários.
- Deploy e Entrega Final
  - A aplicação deve estar hospedada e acessível online.
  - O código-fonte deve ser entregue via GitHub, com instruções claras de uso, além do link do deploy.

## Tecnologias obrigatórias

- Back-end: Python com Django, seguindo arquitetura REST.
- Banco de dados: livre escolha (SQLite, PostgreSQL, etc).
- Front-end: React, Vue, HTML/CSS puro, ou, caso faça um projeto monolítico, os templates devem ser integrados ao projeto.

---

**Nota de interpretação:** o parágrafo de abertura exige aplicação de CRUD de postagens, embora o item resumido "Interações nas Postagens" não enumere as quatro operações. Por segurança acadêmica, o Eco contempla **criar, ler, editar e excluir** publicações.
