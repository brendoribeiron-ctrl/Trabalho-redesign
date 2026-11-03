.Adriel;
.Brendo;
.Emerson;
.Hugo;
.Thailson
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
├── assets/
│   ├── img/
│   │   ├── logo/
│   │   ├── banners/
│   │   ├── produtos/
│   │   └── institucional/
│   └── fonts/
│
├── css/
│   ├── variables.css
│   ├── global.css
│   └── pages/
│       ├── home.css
│       ├── produtos.css
│       ├── solucoes.css
│       ├── sobre.css
│       └── contato.css
│
├── js/
│   ├── main.js
│   └── pages/
│       └── contato.js
│
├── pages/
│   ├── produtos.html
│   ├── solucoes.html
│   ├── sobre.html
│   └── contato.html
│
├── docs/
│   ├── equipe.md
│   ├── requisitos.md
│   └── mapa-do-site.md
│
├── index.html
├── README.md
└── .gitignore
```

## Equipe e branches
| Cargo | Branch | Responsabilidade |
|---|---|---|
| Integrante 01 | `feat/home` | Requisitos, organização da home e documentação |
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

## Componentes

## Figma
Guia de como transformar o design em código: [`docs/figma-para-codigo.md`](docs/figma-para-codigo.md).
