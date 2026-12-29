// Documentação: troca de assunto sem recarregar, item atual da barra lateral, filtro, copiar Markdown e voltar ao topo.
(function () {
  var root = document.documentElement;
  root.classList.add('js');
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  var header = document.querySelector('header');
  function headerHeight() { root.style.setProperty('--hh', header.offsetHeight + 'px'); }
  headerHeight();
  addEventListener('resize', headerHeight);

  // No celular, o índice começa fechado e fecha depois de escolher um assunto.
  var toc = document.querySelector('.toc');
  var narrow = matchMedia('(max-width: 760px)');
  function fitToc() { toc.open = !narrow.matches; }
  fitToc();
  narrow.addEventListener('change', fitToc);
  toc.addEventListener('click', function (e) {
    if (narrow.matches && e.target.closest('nav a')) toc.open = false;
  });
  // No computador, o índice fica sempre aberto.
  toc.querySelector('summary').addEventListener('click', function (e) { if (!narrow.matches) e.preventDefault(); });

  // O título em que a leitura está, na barra lateral.
  var main = document.querySelector('main'), side = document.querySelector('aside'), totop = document.querySelector('.totop');
  var currentSub, ticking = false;
  function spy() {
    ticking = false;
    var line = header.offsetHeight + 40, sub = null;
    main.querySelectorAll('.t2[id]').forEach(function (h) { if (h.getBoundingClientRect().top <= line) sub = h; });
    var link = null;
    if (sub) side.querySelectorAll('li.on .sub a').forEach(function (a) { if (a.hash === '#' + sub.id) link = a; });
    if (link !== currentSub) {
      if (currentSub) currentSub.classList.remove('on');
      currentSub = link;
      if (link) link.classList.add('on');
    }
    totop.classList.toggle('show', scrollY > innerHeight);
  }
  addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(spy); } }, { passive: true });

  // Deixa o assunto atual à vista na barra lateral.
  function mostraItem(suave) {
    var li = side.querySelector('li.on');
    if (!li || narrow.matches) return;
    var r = li.getBoundingClientRect(), s = side.getBoundingClientRect();
    if (r.top < s.top + 40 || r.bottom > s.bottom - 40) side.scrollTo({ top: side.scrollTop + r.top - s.top - 80, behavior: suave && !reduce ? 'smooth' : 'auto' });
  }
  mostraItem(false);
  spy();

  // Trocar de assunto sem recarregar: busca a página do assunto e troca só o conteúdo, o título e o endereço. A barra
  // lateral e a do topo ficam no lugar. Se algo falhar, o navegador abre a página do jeito normal.
  var base = new URL(document.body.dataset.docs, location.href).pathname, paginas = {}, vez = 0, entrada;
  // O endereço muda sem a página recarregar, então os links que ficam precisam ser absolutos.
  document.querySelectorAll('header a, aside a').forEach(function (a) { if (a.getAttribute('href') !== '#') a.href = a.href; });
  document.querySelectorAll('header img').forEach(function (i) { i.src = i.src; });
  function assunto(url) {
    return url.origin === location.origin && url.pathname.indexOf(base) === 0 && /\/$/.test(url.pathname);
  }
  function busca(path) {
    return paginas[path] || (paginas[path] = fetch(path).then(function (r) { if (!r.ok) throw r; return r.text(); })
      .catch(function (e) { delete paginas[path]; throw e; }));
  }
  function vaiPara(hash) {
    var el = hash && document.getElementById(decodeURIComponent(hash.slice(1)));
    scrollTo({ top: el ? el.getBoundingClientRect().top + scrollY - header.offsetHeight - 16 : 0, behavior: 'instant' });
  }
  function abre(url, voltando, y) {
    var minha = ++vez;
    return busca(url.pathname).then(function (texto) {
      if (minha !== vez) return;
      var nova = new DOMParser().parseFromString(texto, 'text/html');
      if (!voltando) {
        history.scrollRestoration = 'manual';
        history.replaceState({ y: scrollY }, '');
        history.pushState({}, '', url.href);
      }
      atual = url.pathname;
      document.title = nova.title;
      ['link[rel=canonical]', 'meta[name=description]', 'link[rel=alternate][hreflang=en]', 'link[rel=alternate][hreflang=pt-BR]', 'link[rel=alternate][hreflang=x-default]']
        .forEach(function (q) { var a = document.head.querySelector(q), b = nova.head.querySelector(q); if (a && b) a.replaceWith(document.importNode(b, true)); });
      var lingua = nova.querySelector('.tp-menu a[hreflang]'), aqui = document.querySelector('.tp-menu a[hreflang]');
      if (lingua && aqui) aqui.href = new URL(lingua.getAttribute('href'), url.href).href;

      side.querySelectorAll('li[data-words]').forEach(function (li) {
        var a = li.querySelector('.nl'), on = a.pathname === url.pathname;
        li.classList.toggle('on', on);
        if (on) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current');
      });
      main.replaceChildren.apply(main, [].slice.call(document.importNode(nova.querySelector('main'), true).childNodes));
      main.classList.remove('entra'); void main.offsetWidth;
      main.classList.add('entra');
      // Numa aba de fundo a animação não anda. O relógio garante que o texto nunca fique escondido.
      clearTimeout(entrada); entrada = setTimeout(function () { main.classList.remove('entra'); }, 500);
      if (y != null) scrollTo({ top: y, behavior: 'instant' }); else vaiPara(url.hash);
      var titulo = main.querySelector('.t1');
      titulo.tabIndex = -1; titulo.focus({ preventScroll: true });
      mostraItem(true);
      spy();
    });
  }
  var atual = location.pathname;
  function linkDe(e) {
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a || a.target || a.hasAttribute('download') || a.hreflang) return null;
    var url = new URL(a.href);
    return assunto(url) ? url : null;
  }
  document.addEventListener('click', function (e) {
    if (e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    var url = linkDe(e);
    if (!url || (url.pathname === location.pathname && url.hash)) return;
    e.preventDefault();
    if (url.pathname === location.pathname) { scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }); return; }
    abre(url).catch(function () { location.href = url.href; });
  });
  // Com o mouse em cima, a página já vem, e o clique troca na hora.
  document.addEventListener('pointerover', function (e) {
    var url = linkDe(e);
    if (url && url.pathname !== location.pathname) busca(url.pathname).catch(function () {});
  });
  // Ao sair do site ou recarregar, a posição volta a ser do navegador.
  addEventListener('pagehide', function () { history.scrollRestoration = 'auto'; });
  addEventListener('popstate', function (e) {
    if (location.pathname === atual) { if (history.scrollRestoration === 'manual') vaiPara(location.hash); return; }
    var url = new URL(location.href);
    abre(url, true, e.state && e.state.y).catch(function () { location.reload(); });
  });

  // Filtro: deixa só os assuntos com todas as palavras digitadas.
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

  // Copiar o Markdown de um assunto, ou da documentação inteira.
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
  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-md], [data-all]');
    if (b) copy(b, b.dataset.md || b.dataset.all);
  });
})();
