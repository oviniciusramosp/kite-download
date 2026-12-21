// Roteiro das cenas (tools/cenas.py desenha a janela do Savanna, cenas.css dá a forma). Cada cena roda só
// enquanto aparece na tela, recomeça depois de uma pausa e, com Reduzir Movimento, mostra direto o resultado.
(function () {
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var STOP = {};

  function kit(fig, tok) {
    var inn = fig.querySelector('.sv-in');
    var k = function () { return fig.clientWidth / parseFloat(fig.style.getPropertyValue('--cw')); };
    var c = {
      inn: inn,
      q: function (s) { return inn.querySelector(s); },
      qa: function (s) { return Array.prototype.slice.call(inn.querySelectorAll(s)); },
      w: function (ms) {
        return new Promise(function (r) { setTimeout(r, reduce ? 0 : ms); }).then(function () { if (fig._tok !== tok) throw STOP; });
      },
      at: function (el, fx, fy) {
        var a = el.getBoundingClientRect(), b = inn.getBoundingClientRect(), s = k();
        return [(a.left + a.width * (fx == null ? .5 : fx) - b.left) / s, (a.top + a.height * (fy == null ? .5 : fy) - b.top) / s];
      },
      move: function (el, fx, fy) {
        var cur = c.q('.cur');
        if (reduce || !cur) return c.w(0);
        var p = c.at(el, fx, fy);
        cur.classList.add('on');
        cur.style.transform = 'translate(' + (p[0] - 4) + 'px,' + (p[1] - 2) + 'px)';
        return c.w(850);
      },
      click: function (el, fx, fy) {
        return c.move(el, fx, fy).then(function () {
          if (reduce) return;
          var cur = c.q('.cur'), p = c.at(el, fx, fy), ring = document.createElement('i');
          cur.classList.add('down');
          ring.className = 'ring';
          ring.style.left = p[0] + 'px'; ring.style.top = p[1] + 'px';
          inn.appendChild(ring);
          setTimeout(function () { ring.remove(); }, 500);
          return c.w(150).then(function () { cur.classList.remove('down'); });
        });
      },
      away: function () { var cur = c.q('.cur'); if (cur) cur.classList.remove('on'); },
      bounce: function (el) { el.classList.remove('bounce'); void el.offsetWidth; el.classList.add('bounce'); },
      // Conta de a até b, com `dec` casas e o texto em volta (fmt recebe o número já formatado).
      count: function (el, a, b, ms, dec, fmt) {
        fmt = fmt || function (x) { return x; };
        var lang = document.documentElement.lang || 'en';
        var f = function (x) { return fmt(x.toLocaleString(lang, { minimumFractionDigits: dec, maximumFractionDigits: dec })); };
        if (reduce) { el.textContent = f(b); return Promise.resolve(); }
        var t0 = performance.now();
        return new Promise(function (r) {
          (function step(t) {
            var x = Math.min(1, (t - t0) / ms), e = 1 - Math.pow(1 - x, 3);
            el.textContent = f(a + (b - a) * e);
            if (x < 1 && fig._tok === tok) requestAnimationFrame(step); else r();
          })(t0);
        });
      },
      // Escreve o texto aos poucos: por letra (ms por letra) ou por palavra.
      type: function (el, text, ms, words, also) {
        var parts = words ? text.split(' ') : text.split(''), i = 0, sep = words ? ' ' : '';
        if (reduce) { el.textContent = text; if (also) also.textContent = text; return c.w(0); }
        return (function next() {
          if (i >= parts.length) return c.w(0);
          var s = parts.slice(0, ++i).join(sep);
          el.textContent = s; if (also) also.textContent = s;
          return c.w(ms).then(next);
        })();
      }
    };
    return c;
  }

  function seq(list, fn, start) {
    return list.reduce(function (p, x, i) { return p.then(function () { return fn(x, i); }); }, start || Promise.resolve());
  }

  var SCENES = {
    // A IA ao lado da página: abre o painel, pede o resumo, pensa e responde.
    ai: function (c) {
      var win = c.q('.win'), btn = c.q('.ib[data-b="sparkle"]'), box = c.q('.composer'), typed = c.q('.composer .typed');
      var text = c.q('.ububble').textContent;
      return c.w(700)
        .then(function () { return c.click(btn); })
        .then(function () { btn.classList.add('on'); c.bounce(btn); win.classList.add('panel-on'); return c.w(800); })
        .then(function () { return c.click(c.q('.composer .in'), .3); })
        .then(function () { box.classList.add('focus'); c.away(); return c.w(300); })
        .then(function () { box.classList.add('typing', 'ready'); return c.type(typed, text, 45); })
        .then(function () { return c.w(250); })
        .then(function () { return c.click(c.q('.composer .send')); })
        .then(function () {
          typed.textContent = ''; box.classList.remove('typing', 'ready');
          c.inn.classList.add('s-sent'); c.away();
          return c.w(1700);
        })
        .then(function () {
          c.inn.classList.add('s-ans');
          return seq(c.qa('.md > *'), function (el) { el.classList.add('in'); return c.w(220); }, c.w(200));
        });
    },

    // Notas do Meet: cada legenda vira uma fala no Feed, ao vivo, e o print da tela entra na hora.
    meet: function (c) {
      var cap = c.q('.cap'), av = c.q('.cav'), nm = c.q('.cn'), tx = c.q('.ctx');
      var rows = c.qa('.mrow');
      var falas = rows.map(function (r) {
        return { row: r, n: +r.dataset.n, text: r.dataset.text || '' };
      });
      return seq(falas, function (f, i) {
        var tile = c.q('.mtile[data-p="' + f.n + '"]'), b = f.row.querySelector('.mav'), p = f.row.querySelector('p');
        c.qa('.mtile.speak').forEach(function (x) { x.classList.remove('speak'); });
        tile.classList.add('speak');
        av.textContent = b.textContent;
        av.style.setProperty('--bg', b.style.getPropertyValue('--bg')); av.style.setProperty('--fg', b.style.getPropertyValue('--fg'));
        nm.textContent = f.row.querySelector('.mh span').textContent;
        tx.textContent = ''; p.textContent = '';
        cap.classList.add('on');
        f.row.classList.add('in', 'live');
        return c.w(200)
          .then(function () { return c.type(tx, f.text, 150, true, p); })
          .then(function () { return c.w(500); })
          .then(function () {
            f.row.classList.remove('live');
            if (i !== 1) return c.w(300);
            var cam = c.q('.meetp .snap'), fl = c.q('.flash');
            return c.click(cam).then(function () {
              cam.classList.add('hot'); fl.classList.add('on');
              return c.w(380);
            }).then(function () {
              fl.classList.remove('on'); cam.classList.remove('hot');
              c.q('.mshot').classList.add('in'); c.away();
              return c.w(900);
            });
          });
      }, c.w(500)).then(function () {
        c.qa('.mtile.speak').forEach(function (x) { x.classList.remove('speak'); });
        cap.classList.remove('on');
        return c.w(200);
      });
    },

    // O link do trabalho abre no perfil Trabalho: a barra lateral passa para ele e o Docs abre lá.
    profiles: function (c) {
      var win = c.q('.win'), lnk = c.q('.lnk');
      return c.w(800)
        .then(function () { return c.move(lnk, .3); })
        .then(function () { lnk.classList.add('hot'); return c.w(250); })
        .then(function () { return c.click(lnk, .3); })
        .then(function () {
          c.away();
          c.inn.classList.add('s-work');
          win.style.setProperty('--tint', '#ec8a3c');
          c.q('.addr .url').textContent = 'docs.google.com';
          return c.w(380);
        })
        .then(function () { c.q('.tab[data-t="novo"]').classList.remove('out'); return c.w(400); });
    },

    // Ler Depois: guarda a aba, que sai da barra lateral, e um item lido sai da lista.
    later: function (c) {
      var btn = c.q('.ib[data-b="bookmark"]'), drop = c.q('.rlp'), cnt = c.q('.rlp .cnt');
      return c.w(800)
        .then(function () { return c.click(btn); })
        .then(function () { btn.classList.add('on'); drop.classList.add('on'); return c.w(700); })
        .then(function () { return c.click(c.q('.rlp .plus')); })
        .then(function () {
          c.bounce(btn);
          c.q('.rl.novo').classList.add('in');
          cnt.textContent = '3';
          var tab = c.q('.tab[data-t="kite"]');
          tab.classList.add('out');
          c.q('.tab[data-t="apple"]').classList.add('sel');
          c.inn.classList.add('s-closed');
          c.q('.addr .url').textContent = 'www.apple.com';
          return c.w(1100);
        })
        .then(function () { return c.click(c.q('.rl[data-i="2"] .ck')); })
        .then(function () { var r = c.q('.rl[data-i="2"]'); r.classList.add('done'); c.bounce(r.querySelector('.c1')); return c.w(700); })
        .then(function () { c.q('.rl[data-i="2"]').classList.add('bye'); c.inn.classList.add('s-done'); cnt.textContent = '2'; c.away(); return c.w(300); });
    },

    // Janela privada: tranca com um clique e só volta com o Touch ID.
    lock: function (c) {
      var btn = c.q('.lockb'), unl = c.q('.unl');
      return c.w(900)
        .then(function () { return c.click(btn); })
        .then(function () { c.inn.classList.add('s-lock'); return c.w(1500); })
        .then(function () { return c.move(unl); })
        .then(function () { unl.classList.add('hot'); return c.click(unl); })
        .then(function () { c.inn.classList.add('s-open'); return c.w(650); })
        .then(function () { c.inn.classList.remove('s-lock'); unl.classList.remove('hot'); c.away(); return c.w(400); })
        .then(function () { c.inn.classList.remove('s-open'); });
    },

    // Anúncios: o menu do site liga o bloqueio e eles somem da página.
    ads: function (c) {
      var win = c.q('.win'), lk = c.q('.addr .lk'), menu = c.q('.smenu'), row = c.q('.smenu .ads');
      return c.w(900)
        .then(function () { return c.move(lk); })
        .then(function () { c.q('.addr').classList.add('hov'); return c.w(450); })
        .then(function () { return c.click(lk); })
        .then(function () {
          menu.style.left = (c.at(lk, 0, 0)[0] - 18) + 'px';
          lk.classList.add('hot'); menu.classList.add('on'); return c.w(700);
        })
        .then(function () { return c.move(row.querySelector('.tg')); })
        .then(function () { row.classList.add('hot'); return c.click(row.querySelector('.tg')); })
        .then(function () { row.classList.add('on'); c.bounce(row.querySelector('.onn')); return c.w(450); })
        .then(function () { win.classList.add('blocked'); return c.w(1200); })
        .then(function () { menu.classList.remove('on'); lk.classList.remove('hot'); row.classList.remove('hot'); c.q('.addr').classList.remove('hov'); c.away(); return c.w(300); });
    },

    // Memória: Liberar Memória hiberna as abas paradas e o número cai.
    memory: function (c) {
      var btn = c.q('.sets .fr'), gb = c.q('.sets .gb'), wk = c.q('.sets .wk'), lt = c.q('.sets .lt'), hb = c.q('.sets .hb'), hbn = c.q('.sets .hb i'), bar = c.q('.mbar i');
      var tabs = c.qa('.sb .tab:not(.sel)'), of = lt.textContent.split(' ')[1];
      return c.w(900)
        .then(function () { return c.move(btn); })
        .then(function () { btn.classList.add('hot'); return c.click(btn); })
        .then(function () {
          btn.classList.remove('hot'); c.away(); hb.classList.add('on');
          bar.style.setProperty('--m', 12);
          c.count(gb, 2.4, .7, 1600, 1, function (x) { return x + ' GB'; });
          c.count(wk, 1.9, .4, 1600, 1, function (x) { return x + ' GB'; });
          c.count(lt, 13, 1, 1600, 0, function (x) { return x + ' ' + of + ' 13'; });
          c.count(hbn, 0, 12, 1600, 0);
          return seq(tabs, function (t) { t.classList.add('sleep'); return c.w(110); });
        });
    }
  };

  function play(fig) {
    var tok = fig._tok = (fig._tok || 0) + 1, scene = SCENES[fig.dataset.scene];
    var inn = fig.querySelector('.sv-in');
    if (!scene) return;
    (function round() {
      inn.innerHTML = fig._orig;
      inn.className = 'sv-in';
      fig.classList.remove('fade');
      scene(kit(fig, tok))
        .then(function () { if (reduce) throw STOP; return kit(fig, tok).w(3000); })
        .then(function () { fig.classList.add('fade'); return kit(fig, tok).w(480); })
        .then(round, function (e) { if (e !== STOP) console.error(e); });
    })();
  }

  var figs = document.querySelectorAll('.sv[data-scene]');
  if (!figs.length) return;
  var size = new ResizeObserver(function (es) {
    es.forEach(function (e) {
      var f = e.target;
      f.querySelector('.sv-in').style.setProperty('--k', f.clientWidth / parseFloat(f.style.getPropertyValue('--cw')));
    });
  });
  var seen = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      var fig = e.target;
      if (e.isIntersecting && !fig._on) { fig._on = true; play(fig); }
      else if (!e.isIntersecting && fig._on) { fig._on = false; fig._tok++; }
    });
  }, { threshold: .35 });
  Array.prototype.forEach.call(figs, function (fig) {
    fig._orig = fig.querySelector('.sv-in').innerHTML;
    size.observe(fig);
    seen.observe(fig);
  });
})();
