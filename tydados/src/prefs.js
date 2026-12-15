const prefsSalvas = (() => {
  try { return JSON.parse(localStorage.getItem('tydados_prefs_v1')) || {}; } catch { return {}; }
})();

const selTema = document.getElementById('selectTema');
const selCor = document.getElementById('selectCor');
const selFonte = document.getElementById('selectFonte');

function aplicarPrefs(prefs) {
  const atual = {
    tema: prefs.tema || 'claro',
    cor: prefs.cor || 'azul',
    fonte: prefs.fonte || 'normal'
  };
  document.body.setAttribute('data-theme', atual.tema);
  document.body.setAttribute('data-accent', atual.cor);
  document.body.setAttribute('data-font', atual.fonte);
  if (selTema) selTema.value = atual.tema;
  if (selCor) selCor.value = atual.cor;
  if (selFonte) selFonte.value = atual.fonte;
  localStorage.setItem('tydados_prefs_v1', JSON.stringify(atual));
}

aplicarPrefs(prefsSalvas);

[selTema, selCor, selFonte].forEach((el) => {
  el?.addEventListener('change', () => {
    aplicarPrefs({
      tema: selTema.value,
      cor: selCor.value,
      fonte: selFonte.value
    });
  });
});
