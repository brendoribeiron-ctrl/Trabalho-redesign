# Trabalho-redesign

Projeto acadêmico de redesign do site institucional da Barreiras Informática.

## Aviso acadêmico
Este repositório foi organizado para estudo e desenvolvimento de um redesign estático do site institucional. O objetivo é praticar organização de projeto, HTML, CSS, JavaScript e Bootstrap em contexto acadêmico, sem apresentar o resultado como site oficial da empresa.

## Objetivo
- Modernizar a apresentação institucional da marca.
- Organizar o conteúdo em páginas objetivas.
- Garantir responsividade e boa navegação.
- Preparar o projeto para desenvolvimento em equipe e publicação no GitHub Pages.

## Tecnologias
- HTML5
- CSS3
- JavaScript
- Bootstrap 5.3.8 via CDN
- GitHub Pages (hospedagem estática prevista)

## Como funciona o Bootstrap CDN
O Bootstrap é carregado via CDN no HTML, diretamente no `<head>` com um link para a versão 5.3.8. Isso significa que o navegador baixa os arquivos da biblioteca de um servidor externo. Não é necessário instalar o Bootstrap localmente nem copiar a biblioteca para o projeto. A versão precisa ser mantida consistente em todas as páginas.

## Como abrir localmente
- Abra a pasta no VS Code.
- Use uma extensão como Live Server ou um servidor local simples.
- Evite abrir diretamente com `file://` em páginas que dependam de caminhos relativos e recursos externos.

## Mapa de páginas
- `index.html`: apresentação principal e acesso às seções do site.
- `pages/produtos.html`: catálogo e categorias de produtos.
- `pages/solucoes.html`: soluções e serviços empresariais.
- `pages/sobre.html`: apresentação institucional da empresa.
- `pages/contato.html`: contatos e canais de comunicação.

## Estrutura de pastas
```text
Trabalho-redesign/
├── assets/img/{logo,banners,produtos,institucional}/   imagens do projeto
├── assets/fonts/
├── components/        header.html e footer.html compartilhados
├── css/
│   ├── variables.css  tokens do Design System
│   ├── global.css     estilos globais
│   └── pages/         home, produtos, solucoes, sobre, contato
├── js/
│   ├── main.js
│   ├── components.js  carrega header/footer (precisa de servidor)
│   └── pages/contato.js
├── pages/             produtos, solucoes, sobre, contato
├── docs/              equipe, requisitos, mapa do site, Figma, issues
├── .github/           templates de Pull Request e Issue
└── index.html
```

## Equipe e branches
| Cargo | Branch | Responsabilidade |
|---|---|---|
| 01 — Brendo | `feat/home` | Requisitos, organização da home e documentação |
| Integrante 02 | `feat/layout-global` | Design system, header, footer, variáveis e CSS global |
| Integrante 03 | `feat/catalogo-produtos` | Página de produtos |
| Integrante 04 | `feat/solucoes-b2b` | Página de soluções/serviços |
| Integrante 05 | `feat/institucional` | Página sobre a empresa |
| Integrante 06 | `feat/contato` | Página de contato e experiência do usuário |

## Fluxo Git
- `main` fica como branch principal integrada.
- Cada integrante trabalha em uma branch específica.
- Antes de desenvolver, é ideal sincronizar a branch base com `origin/main`.
- Ao concluir entrega, abrir Pull Request para revisão.

## Convenção de commits
- `feat:` nova funcionalidade ou seção
- `fix:` correção
- `style:` ajustes visuais
- `refactor:` reorganização interna
- `docs:` documentação
- `chore:` manutenção da estrutura

## GitHub Pages
A publicação final é estática e depende da habilitação correta do GitHub Pages no repositório. Esse projeto não inclui backend, banco de dados ou checkout.

## Limitações conhecidas
- Não há integração real de formulário.
- Não há loja, carrinho ou pagamento.
- Conteúdo institucional e comercial deve continuar sendo validado com fontes confiáveis.

## Créditos e fontes
As informações e imagens devem ser usadas conforme disponível nas fontes confiáveis do projeto e do site oficial da empresa. Quando não houver confirmação, o conteúdo deve ser evitado ou marcado como pendente de validação.

## Integrantes
Veja [`docs/integrantes.md`](docs/integrantes.md) e [`docs/equipe.md`](docs/equipe.md).

## Figma
Guia de como transformar o design em código: [`docs/figma-para-codigo.md`](docs/figma-para-codigo.md).
Arquivo: https://www.figma.com/design/Ne6a0EJfcdxATzEYJGgXXb/Trabalho-de-redesign

## Começando (todo integrante)
1. `git clone` do repositório e abra no VS Code.
2. Rode com Live Server (header/footer não carregam com `file://`).
3. `git switch sua-branch` e `git pull origin main` para receber as atualizações.
4. Edite só os arquivos da sua área (`docs/equipe.md`). Abra Pull Request para a `main`.
