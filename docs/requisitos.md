# Requisitos

## Funcionais
- Apresentar a empresa em uma página inicial clara e responsável.
- Organizar páginas internas para produtos, soluções, sobre e contato.
- Garantir navegação simples e consistente entre as páginas.
- Usar Bootstrap 5 via CDN para grid e componentes visuais.
- Incluir estilização própria com CSS e variáveis globais.
- Preservar conteúdo acadêmico e institucional sem inventar dados não confirmados.

## Não funcionais
- Layout responsivo em desktop, tablet e mobile.
- HTML semântico e acessibilidade básica.
- Códigos/links organizados e caminhos corretos.
- Estrutura de arquivos clara para colaboração em equipe.
- Manutenção mais simples por divisão de CSS por página.

## Itens pendentes de confirmação
- Dados empresariais exatos (endereço, telefone, e-mail, horário, redes sociais).
- Serviços e soluções que precisam ser validados no site de referência.
- Imagens e identidade visual oficial.

## Limites do escopo
- Sem backend, login, checkout, carrinho ou banco de dados.
- Formulários devem ser demonstrativos quando necessário.
- Não há publicação oficial confirmada do GitHub Pages.

## Requisitos da Home (integrante 01)
- Hero com título, texto de apoio e dois botões (Ver produtos, Fale conosco).
- Atalhos para as quatro páginas internas (Produtos, Soluções, Sobre, Contato).
- Categorias (Informática, Papelaria, Móveis de escritório) e bloco de soluções B2B, com textos confirmados no site de referência (`docs/conteudo-site-referencia.md`).
- Chamada final para a página de contato.
- Header e footer vêm de `components/` (integrante 02); a Home só reserva `#site-header` e `#site-footer`.
- Cores, espaçamentos e raios usam `var(--...)` com valores de reserva até o Design System ser publicado.
- Imagem principal ainda pendente (foto da fachada em `assets/img/banners/`, aguardando autorização de uso).
