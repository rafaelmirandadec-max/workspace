(function () {
  var raiz = document.querySelector('.jd');
  if (!raiz) return;
  // Menu do celular: teclado e aria-expanded (funciona sem script pelo checkbox)
  var toggle = raiz.querySelector('#jd-menu-toggle');
  var botao = raiz.querySelector('.jd-menu-botao');
  if (toggle && botao) {
    var sync = function () { botao.setAttribute('aria-expanded', toggle.checked ? 'true' : 'false'); };
    toggle.addEventListener('change', sync);
    botao.addEventListener('keydown', function (e) {
      if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); toggle.checked = !toggle.checked; sync(); }
    });
    raiz.querySelectorAll('.jd-menu a').forEach(function (a) {
      a.addEventListener('click', function () { toggle.checked = false; sync(); });
    });
  }
  // Ano do rodapé
  raiz.querySelectorAll('[data-jd-ano]').forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
