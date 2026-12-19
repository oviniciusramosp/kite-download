// Documentação: tema, item atual da barra lateral, filtro, copiar Markdown e voltar ao topo.
(function () {
  var root = document.documentElement;
  root.classList.add('js');
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Tema claro ou escuro, a mesma escolha da página inicial.
  var theme = document.querySelector('.theme');
  if (theme) theme.addEventListener('click', function () {
    var dark = !root.classList.contains('dark-on');
    root.classList.toggle('dark-on', dark);
    root.dataset.theme = dark ? 'dark' : 'light';
    try { localStorage.setItem('kite-theme', root.dataset.theme); } catch (e) {}
  });

  var header = document.querySelector('header');
  function headerHeight() { root.style.setProperty('--hh', header.offsetHeight + 'px'); }
  headerHeight();
  addEventListener('resize', headerHeight);

  // No celular, o índice começa fechado e fecha depois de escolher uma seção.
  var toc = document.querySelector('.toc');
  var narrow = matchMedia('(max-width: 900px)');
  function fitToc() { toc.open = !narrow.matches; }
  fitToc();
  narrow.addEventListener('change', fitToc);
  toc.addEventListener('click', function (e) {
    if (narrow.matches && e.target.closest('nav a')) toc.open = false;
  });
  // No computador, o índice fica sempre aberto.
  toc.querySelector('summary').addEventListener('click', function (e) { if (!narrow.matches) e.preventDefault(); });

  // Seções entram ao chegar na tela.
  var sections = [].slice.call(document.querySelectorAll('.doc'));
  if ('IntersectionObserver' in window && !reduce) {
    var shown = new IntersectionObserver(function (list) {
      list.forEach(function (it) { if (it.isIntersecting) { it.target.classList.add('in'); shown.unobserve(it.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    sections.forEach(function (s) { shown.observe(s); });
  } else sections.forEach(function (s) { s.classList.add('in'); });
  // Quem chega por um link de seção já vê o conteúdo.
  if (location.hash) {
    var target = document.getElementById(location.hash.slice(1));
    var sec = target && target.closest('.doc');
    if (sec) sec.classList.add('in');
  }

  // Item atual: a última seção e o último título que passaram do topo.
  var items = {};
  document.querySelectorAll('aside li[data-words]').forEach(function (li) {
    items[li.querySelector('.nl').getAttribute('href').slice(1)] = li;
  });
  var heads = [].slice.call(document.querySelectorAll('.doc h3[id]'));
  var current, currentSub, ticking = false;
  var side = document.querySelector('aside');
  function spy() {
    ticking = false;
    var line = header.offsetHeight + 40, sec = sections[0], sub = null;
    for (var i = 0; i < sections.length; i++) {
      if (sections[i].getBoundingClientRect().top - line <= 0) sec = sections[i]; else break;
    }
    for (var j = 0; j < heads.length; j++) {
      var top = heads[j].getBoundingClientRect().top - line;
      if (top <= 0 && sec.contains(heads[j])) sub = heads[j];
      if (top > 0) break;
    }
    if (sec !== current) {
      if (current && items[current.id]) items[current.id].classList.remove('on');
      current = sec;
      var li = items[sec.id];
      if (li) {
        li.classList.add('on');
        if (!narrow.matches) {
          var r = li.getBoundingClientRect(), s = side.getBoundingClientRect();
          if (r.top < s.top + 40 || r.bottom > s.bottom - 40) side.scrollTo({ top: side.scrollTop + r.top - s.top - 80, behavior: reduce ? 'auto' : 'smooth' });
        }
      }
    }
    var link = sub && document.querySelector('.sub a[href="#' + sub.id + '"]');
    if (link !== currentSub) {
      if (currentSub) currentSub.classList.remove('on');
      currentSub = link;
      if (link) link.classList.add('on');
    }
    totop.classList.toggle('show', scrollY > innerHeight);
  }
  var totop = document.querySelector('.totop');
  addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(spy); } }, { passive: true });
  spy();

  // Filtro: deixa só as seções com todas as palavras digitadas.
  var input = document.querySelector('.filter input');
  var none = document.querySelector('.none');
  function fold(s) { return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); }
  input.addEventListener('input', function () {
    var words = fold(input.value).split(/\s+/).filter(Boolean), any = false;
    document.querySelectorAll('.ng').forEach(function (g) {
      var some = false;
      g.querySelectorAll('li[data-words]').forEach(function (li) {
        var text = fold(li.dataset.words);
        var ok = words.every(function (w) { return text.indexOf(w) >= 0; });
        li.hidden = !ok;
        some = some || ok;
      });
      g.hidden = !some;
      any = any || some;
    });
    none.hidden = any;
  });
  input.addEventListener('keydown', function (e) {
    if (e.key !== 'Enter') return;
    var first = document.querySelector('aside li[data-words]:not([hidden]) .nl');
    if (first) { first.click(); input.blur(); }
  });

  // Copiar o Markdown de uma seção, ou da documentação inteira.
  var copied = document.body.dataset.copied;
  function copy(btn, url) {
    var label = btn.querySelector('span'), before = label.textContent;
    fetch(url).then(function (r) { if (!r.ok) throw r; return r.text(); })
      .then(function (t) { return navigator.clipboard.writeText(t); })
      .then(function () {
        btn.classList.add('done');
        label.textContent = copied;
        setTimeout(function () { btn.classList.remove('done'); label.textContent = before; }, 1600);
      })
      .catch(function () { location.href = url; });
  }
  document.querySelectorAll('[data-md]').forEach(function (b) { b.addEventListener('click', function () { copy(b, b.dataset.md); }); });
  document.querySelectorAll('[data-all]').forEach(function (b) { b.addEventListener('click', function () { copy(b, b.dataset.all); }); });
})();
