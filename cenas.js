// Roteiro das cenas animadas (tools/cenas.py desenha, cenas.css dá a forma). Cada cena só roda enquanto aparece na tela,
// recomeça sozinha depois de uma pausa e, com Reduzir Movimento, mostra direto o estado final, sem cursor.
(function () {
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var STOP = {};

  function kit(fig, tok) {
    var inn = fig.querySelector('.sv-in');
    var c = {
      inn: inn,
      q: function (s) { return inn.querySelector(s); },
      qa: function (s) { return Array.prototype.slice.call(inn.querySelectorAll(s)); },
      w: function (ms) {
        return new Promise(function (r) { setTimeout(r, reduce ? 0 : ms); }).then(function () { if (fig._tok !== tok) throw STOP; });
      },
      at: function (el, fx, fy) {
        var k = fig.clientWidth / 720, a = el.getBoundingClientRect(), b = inn.getBoundingClientRect();
        return [(a.left + a.width * (fx == null ? .5 : fx) - b.left) / k, (a.top + a.height * (fy == null ? .5 : fy) - b.top) / k];
      },
      move: function (el, fx, fy) {
        var cur = c.q('.cur');
        if (reduce || !cur) return c.w(0);
        var p = c.at(el, fx, fy);
        cur.classList.add('on');
        cur.style.transform = 'translate(' + (p[0] - 3) + 'px,' + (p[1] - 2) + 'px)';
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
          setTimeout(function () { ring.remove(); }, 600);
          return c.w(160).then(function () { cur.classList.remove('down'); });
        });
      },
      away: function () {
        var cur = c.q('.cur');
        if (cur) cur.classList.remove('on');
      },
      // Conta um número de a até b, com casas decimais.
      count: function (el, a, b, ms, dec) {
        if (reduce) { el.textContent = b.toFixed(dec); return Promise.resolve(); }
        var t0 = performance.now();
        return new Promise(function (r) {
          (function f(t) {
            var x = Math.min(1, (t - t0) / ms), e = 1 - Math.pow(1 - x, 3);
            el.textContent = (a + (b - a) * e).toFixed(dec);
            if (x < 1 && fig._tok === tok) requestAnimationFrame(f); else r();
          })(t0);
        });
      },
      type: function (el, text, ms) {
        if (reduce) { el.textContent = text; return c.w(0); }
        var words = text.split(' '), i = 0;
        el.textContent = '';
        return (function next() {
          if (i >= words.length) return c.w(0);
          el.textContent = words.slice(0, ++i).join(' ');
          return c.w(ms).then(next);
        })();
      }
    };
    return c;
  }

  var SCENES = {
    ai: function (c) {
      var w = c.q('.w');
      return c.w(700)
        .then(function () { return c.click(c.q('.w-ai')); })
        .then(function () { w.classList.add('panel-on'); return c.w(900); })
        .then(function () { return c.click(c.q('.chip')); })
        .then(function () { c.inn.classList.add('s-ask'); c.away(); return c.w(450); })
        .then(function () { c.inn.classList.add('s-think'); return c.w(1500); })
        .then(function () {
          c.inn.classList.add('s-ans');
          return c.qa('.answer li').reduce(function (p, li) {
            return p.then(function () { li.classList.add('in'); return c.w(380); });
          }, c.w(250));
        });
    },

    memory: function (c) {
      var tabs = c.qa('[data-tab="z"]'), gb = c.q('.gb'), fr = c.q('.fr'), bar = c.q('.mem-bar i');
      var used = 3.4, step = 2.2 / tabs.length;
      return tabs.reduce(function (p, tab, n) {
        return p.then(function () { return c.w(n ? 650 : 900); }).then(function () {
          tab.classList.add('fz');
          var a = used; used -= step;
          bar.style.setProperty('--m', (85 - 55 * (n + 1) / tabs.length) + '%');
          if (n === 0) c.q('.mem-free').classList.add('on');
          c.count(fr, 3.4 - a, 3.4 - used, 500, 1);
          return c.count(gb, a, used, 500, 1);
        });
      }, Promise.resolve());
    },

    meet: function (c) {
      var cap = c.q('.cap'), av = c.q('.cap .av'), nm = c.q('.cap .nm'), tx = c.q('.cap .tx');
      var falas = c.qa('.fala[data-n]');
      return falas.reduce(function (p, f, n) {
        return p.then(function () {
          var who = c.q('.p[data-p="' + n + '"]'), b = f.querySelector('b');
          c.qa('.p.speak').forEach(function (x) { x.classList.remove('speak'); });
          who.classList.add('speak');
          av.textContent = b.textContent;
          av.style.setProperty('--a', b.style.getPropertyValue('--a'));
          nm.textContent = f.querySelector('span').textContent;
          tx.textContent = '';
          cap.classList.add('on');
          return c.w(250)
            .then(function () { return c.type(tx, f.querySelector('p').textContent, 170); })
            .then(function () { return c.w(250); })
            .then(function () { f.classList.add('in'); return c.w(700); })
            .then(function () {
              if (n !== 1) return;
              var fl = c.q('.flash');
              fl.classList.add('on');
              return c.w(350).then(function () { c.q('.fala.foto').classList.add('in'); fl.classList.remove('on'); return c.w(700); });
            });
        });
      }, c.w(600)).then(function () {
        c.qa('.p.speak').forEach(function (x) { x.classList.remove('speak'); });
        cap.classList.remove('on');
        var segs = c.qa('.seg span');
        return c.w(500).then(function () { return c.click(segs[1]); }).then(function () {
          segs[0].classList.remove('on'); segs[1].classList.add('on');
          c.inn.classList.add('s-ata');
          return c.w(300);
        }).then(function () { c.away(); });
      });
    },

    profiles: function (c) {
      var lnk = c.q('.lnk'), w = c.q('.w'), name = c.q('.pname');
      return c.w(700)
        .then(function () { return c.move(lnk, .35); })
        .then(function () { lnk.classList.add('hot'); return c.w(300); })
        .then(function () { return c.click(lnk, .35); })
        .then(function () {
          c.away();
          w.style.setProperty('--pc', '#0a84ff');
          name.style.opacity = 0;
          c.q('.tab[data-tab="slack"]').classList.remove('on');
          c.q('.tab.newdoc').classList.add('on');
          c.inn.classList.add('s-work');
          c.q('.w-addr span').textContent = 'docs.google.com';
          c.q('.toast').classList.add('on');
          return c.w(260);
        })
        .then(function () { name.textContent = name.dataset.alt; name.style.opacity = 1; return c.w(2000); })
        .then(function () { c.q('.toast').classList.remove('on'); });
    },

    later: function (c) {
      var keys = c.q('.keys');
      return c.w(900)
        .then(function () { keys.classList.add('on'); return c.w(800); })
        .then(function () {
          keys.classList.remove('on');
          var tabs = c.qa('.tab');
          c.q('.tab[data-tab="go"]').classList.add('gone');
          tabs[tabs.length - 1].classList.add('on');
          c.q('.article').style.opacity = .25;
          c.q('.w-addr span').textContent = 'youtube.com';
          return c.w(350);
        })
        .then(function () { c.q('.rl.novo').classList.add('in'); return c.w(1300); })
        .then(function () { return c.click(c.q('.rl.feito .ck')); })
        .then(function () { c.q('.rl.feito').classList.add('done'); return c.w(800); })
        .then(function () { c.q('.rl.feito').classList.add('bye'); c.away(); return c.w(300); });
    },

    lock: function (c) {
      var btn = c.q('.cover button');
      return c.w(1500)
        .then(function () { c.inn.classList.add('s-lock'); return c.w(2600); })
        .then(function () { return c.click(btn); })
        .then(function () { btn.classList.add('pulse'); return c.w(900); })
        .then(function () { c.inn.classList.remove('s-lock'); c.away(); return c.w(300); });
    },

    ads: function (c) {
      var cnt = c.q('.cnt'), sh = c.q('.shield'), n = 0;
      return c.qa('.ad').reduce(function (p, ad) {
        return p.then(function () { return c.w(1000); }).then(function () {
          ad.classList.add('hit');
          return c.w(400);
        }).then(function () {
          ad.classList.add('gone');
          sh.classList.remove('bump'); void sh.offsetWidth; sh.classList.add('bump');
          return c.count(cnt, n, n += 4, 350, 0);
        });
      }, c.w(600));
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
        .then(function () { if (reduce) throw STOP; return kit(fig, tok).w(2800); })
        .then(function () { fig.classList.add('fade'); return kit(fig, tok).w(480); })
        .then(round, function () {});
    })();
  }

  var figs = document.querySelectorAll('.sv[data-scene]');
  if (!figs.length) return;
  var size = new ResizeObserver(function (es) {
    es.forEach(function (e) { e.target.querySelector('.sv-in').style.setProperty('--k', e.target.clientWidth / 720); });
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
