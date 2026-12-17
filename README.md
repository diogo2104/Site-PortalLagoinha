# Portal Lagoinha

Projeto web desenvolvido para o Portal Lagoinha, com foco na apresentação de informações e conteúdos locais.

## Páginas identificadas
- Página inicial e publicações.
- Eventos, utilidade pública, contato e página institucional.
- Interface de acesso administrativo.

## Tecnologias
HTML, CSS e JavaScript.

## Executar localmente
Na raiz do projeto, com Python 3 instalado:

```sh
python -m http.server 8000 --directory public
```

Abra http://localhost:8000. O portal é estático; não exige banco de dados.

## Estrutura
- `public/index.html`: página inicial.
- `public/pages/`: páginas internas.
- `public/post/`: publicações.
- `public/js/`: scripts.

## Estado e segurança
Este repositório contém uma interface estática, sem os endpoints PHP de login/administração. Nesta revisão, a coleta de credenciais foi desabilitada e cookies/parâmetros de URL não concedem acesso administrativo. Qualquer implementação futura deve autenticar e autorizar no servidor. Não inclua segredos no JavaScript ou HTML público.

**Autor:** Diogo Alessandro de Paula.

## Verificação

Execute `node --check public/js/script.js` e revise navegação, mídia e acessibilidade em navegador. Não há validação de autenticação real. A revisão permanece em branch separada até homologação.
