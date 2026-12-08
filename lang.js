// Shows the page in Portuguese or English: the visitor's choice, else the browser's language.
(function () {
  var html = document.documentElement;
  function set(lang) {
    html.lang = lang;
    var t = document.querySelector('meta[name="title-' + lang + '"]');
    if (t) document.title = t.content;
    setVideos();
  }
  // Videos in the visitor's language: one file each, so the other is never downloaded.
  function setVideos() {
    var key = html.lang === 'pt-BR' ? 'ptBr' : 'en';
    var poster = html.lang === 'pt-BR' ? 'posterPtBr' : 'posterEn';
    document.querySelectorAll('video[data-en]').forEach(function (v) {
      var src = v.dataset[key];
      if (v.getAttribute('src') === src) return;
      v.poster = v.dataset[poster];
      v.src = src;
      v.play().catch(function () {});
    });
  }
  var saved = null;
  try { saved = localStorage.getItem('lang'); } catch (e) {}
  set(saved || ((navigator.language || '').toLowerCase().indexOf('pt') === 0 ? 'pt-BR' : 'en'));
  document.addEventListener('DOMContentLoaded', function () {
    setVideos();
    var b = document.querySelector('.switch');
    if (!b) return;
    b.addEventListener('click', function () {
      var next = html.lang === 'pt-BR' ? 'en' : 'pt-BR';
      set(next);
      try { localStorage.setItem('lang', next); } catch (e) {}
    });
  });
})();
