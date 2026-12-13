# Arquitetura e escopo técnico

## Organização do código

public/index.html: início; public/pages: seções; public/post: matérias; public/js/script.js: interações; public/css: estilos.

## Fluxo de execução

```text
Navegador --> arquivos HTML/CSS/JS --> conteúdo e mídia
```

## Estado da implementação

Site estático sem endpoints PHP de autenticação. PR #2 desabilita credenciais e acesso simulado. Não considerar cookies como autorização.

A descrição considera a branch principal e identifica separadamente propostas em revisão. Um pull request não comprova que uma alteração foi integrada ou testada.

## Validação para entrega

python -m http.server 8000 --directory public; node --check public/js/script.js; testar links, mídia e teclado. Não coletar credenciais reais.

## Decisões de manutenção

Preservar compatibilidade e arquivos de usuários, revisar alterações por pull request quando houver impacto funcional e registrar somente resultados de testes efetivamente executados. Não incluir credenciais, dados de clientes ou artefatos de produção no repositório.
