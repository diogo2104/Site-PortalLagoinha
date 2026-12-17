# Portal Lagoinha

**Resumo técnico:** Portal estático de conteúdo local, com HTML, CSS e JavaScript.

**Para revisão de código:** [Arquitetura](docs/architecture-overview.md) · [Segurança](SECURITY.md) · [Revisão em andamento](https://github.com/diogo2104/Site-PortalLagoinha/pull/2) · [CI](https://github.com/diogo2104/Site-PortalLagoinha/actions)

**Validação (17/12/2026):** A revisão inclui verificação de referências HTML; navegação, mídia e acesso administrativo ainda exigem validação. As alterações do PR não equivalem a uma versão homologada.

Projeto web desenvolvido para o Portal Lagoinha, com foco na apresentação de informações e conteúdos locais.

## Páginas identificadas
- Página inicial e publicações.
- Eventos, utilidade pública, contato e página institucional.
- Interface de acesso administrativo.

## Tecnologias
HTML, CSS e JavaScript.

## Executar localmente
Clone o repositório e abra `public/index.html` no navegador. Para testar navegação e recursos sob HTTP, utilize um servidor estático local apontando para `public/`.

## Estrutura
- `public/index.html`: página inicial.
- `public/pages/`: páginas internas.
- `public/post/`: publicações.
- `public/js/`: scripts.

## Estado e segurança
Este repositório contém a interface web. A existência de uma tela de login não comprova autenticação segura no servidor; valide controle de acesso, formulários e tratamento de dados antes de disponibilizar áreas administrativas em produção. Não inclua segredos no JavaScript ou HTML público.

**Autor:** Diogo Alessandro de Paula.
