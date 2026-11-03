// Carrega header e footer compartilhados. Dono: integrante 02.
// Cada página define <body data-root=""> (index) ou <body data-root="../"> (pages/).
// Precisa de servidor (Live Server / GitHub Pages); não funciona com file://.
(function () {
  const root = document.body.dataset.root || "";

  async function carregar(seletor, arquivo) {
    const alvo = document.querySelector(seletor);
    if (!alvo) return;
    try {
      const resposta = await fetch(root + "components/" + arquivo);
      if (!resposta.ok) throw new Error(resposta.status);
      alvo.innerHTML = (await resposta.text()).replaceAll("{{root}}", root);
    } catch (erro) {
      console.error("Falha ao carregar " + arquivo, erro);
    }
  }

  carregar("#site-header", "header.html");
  carregar("#site-footer", "footer.html");
})();
