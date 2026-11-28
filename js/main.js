// Scripts globais compartilhados.
// Marca o link da página atual no cabeçalho (o header é carregado depois por js/components.js).
(function () {
  function marcarPaginaAtual() {
    var atual = location.pathname.split('/').pop() || 'index.html';
    var achou = false;
    document.querySelectorAll('.site-header__link').forEach(function (a) {
      if (a.getAttribute('href').split('/').pop() === atual) {
        a.setAttribute('aria-current', 'page');
        achou = true;
      }
    });
    return achou;
  }
  var alvo = document.getElementById('site-header');
  if (!alvo) return;
  new MutationObserver(function (_, obs) { if (marcarPaginaAtual()) obs.disconnect(); })
    .observe(alvo, { childList: true, subtree: true });
})();
