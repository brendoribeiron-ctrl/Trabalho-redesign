# Figma → código (guia da equipe)

Link oficial do Figma: **PREENCHER** (colar aqui o link do arquivo "Redesign — Barreiras Informática")

## Regra de ouro
Cada pessoa só mexe no **seu frame** do Figma e nos **seus arquivos** (ver `equipe.md`).

## Estrutura do arquivo Figma
1. `00 - Briefing` — objetivo, referências, mapa do site
2. `01 - Design System` — cores, fontes, espaçamentos, botões, cards, navbar, footer
3. `02 - Desktop` — um frame por página (1440px)
4. `03 - Mobile` — um frame por página (390px)
5. `04 - Protótipo` — navegação entre telas

## Frames por integrante
| Integrante | Branch | Frame no Figma | Link do frame |
|---|---|---|---|
| 01 | `feat/home` | Home | PREENCHER |
| 02 | `feat/layout-global` | Design System + Header/Footer | PREENCHER |
| 03 | `feat/catalogo-produtos` | Produtos | PREENCHER |
| 04 | `feat/solucoes-b2b` | Soluções | PREENCHER |
| 05 | `feat/institucional` | Sobre | PREENCHER |
| 06 | `feat/contato` | Contato | PREENCHER |

## Passo a passo (para qualquer integrante)
1. `git switch sua-branch` e `git pull`.
2. No Figma, selecione o **seu frame** e copie o link (botão direito → *Copy link to selection*).
3. No Claude Code (com o Figma MCP conectado), cole o prompt abaixo trocando `<LINK>`.
4. Abra a página no navegador com Live Server (não use `file://`) e compare com o Figma em desktop, tablet e mobile.
5. `git add`, `git commit -m "feat: ..."`, `git push` e abra o Pull Request para a `main`.

## Prompt padrão para o agente
```
Analise o frame do Figma <LINK> usando o Figma MCP e implemente a interface
no projeto existente.

Use apenas HTML5, CSS3, JavaScript e Bootstrap 5.3.8 via CDN. Não use React,
Tailwind nem outro framework. Use as variáveis de css/variables.css (var(--...))
em vez de cores e tamanhos soltos. Layout responsivo para 1440px, 768px e 390px.
Não exporte o frame como imagem: escreva HTML real.

Antes de editar, liste os arquivos que pretende criar ou alterar. Altere SOMENTE
os arquivos da minha área: <ARQUIVOS DO INTEGRANTE>. Não altere main nem arquivos
de outros integrantes. Não invente dados da empresa (telefone, endereço, horário,
preços); se faltar, deixe o texto marcado como "PENDENTE DE VALIDAÇÃO".
```

## Design System → CSS
O integrante 02 transfere as cores, fontes e espaçamentos do Figma para `css/variables.css`
(ex.: `--cor-primaria`, `--fonte-base`, `--espaco-md`). Mudou no Figma, atualiza aqui e avisa o grupo.

## Caminhos (GitHub Pages)
- `index.html`: `css/...`, `js/...`, `assets/...`
- `pages/*.html`: `../css/...`, `../js/...`, `../assets/...`
- Nunca usar caminho absoluto começando com `/`.
