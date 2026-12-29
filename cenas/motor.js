// O motor das cenas do Savanna: toca um roteiro sobre uma janela desenhada em HTML. Não depende do site.
//
// A cena é um <figure class="sv"> (tools/cenas.py) com o roteiro em JSON no data-roteiro. Os passos são os mesmos do
// SceneStep das Novidades do navegador (Features/WhatsNewScene.swift):
//
//   ["wait", s]          espera
//   ["move", "peça"]     o cursor vai até a peça, que fica com o hover
//   ["click", "peça"]    vai até ela, se ainda não estiver, e clica
//   ["on", ["marca"]]    liga marcas; ["off", ["marca"]] desliga
//   ["type", "texto", s] escreve um texto aos poucos, com s segundos por letra (ou por palavra, com data-por="palavra")
//   ["count", "nome", s] conta os números com esse nome, sem segurar o roteiro
//   ["hideCursor"]       esconde o cursor
//
// No HTML, o desenho diz como reage, e o motor não conhece nenhuma cena:
//   data-n="a b"         os nomes da peça
//   data-on="marca:classe outra:classe"   as classes que cada marca liga ("!marca", enquanto desligada)
//   data-quando="marca !outra"            só aparece com essas marcas (e sem as com "!")
//   data-texto="…"       o texto que o "type" escreve
//   data-de, data-ate, data-casas, data-modelo="{} GB"   o número que o "count" conta
//   data-hover           quem recebe o hover no lugar da peça (o ancestral mais perto)
//
// A cena toca uma vez e fica parada no fim, com a classe "acabou" (que mostra o botão .replay, se houver um) e o evento
// cena-fim. data-vezes="2" no figure toca mais vezes antes de parar.
//
// Tudo que muda é marca, texto ou número, então voltar ao começo é só apagar isso, sem recriar nada.
(function () {
  'use strict';
  var calm = matchMedia('(prefers-reduced-motion: reduce)');
  var TRAVEL = 700, STOP = {};

  function list(x) { return x == null ? [] : Array.isArray(x) ? x : [x]; }
  function words(s) { return (s || '').split(/\s+/).filter(Boolean); }

  function Cena(fig) {
    this.fig = fig;
    this.inn = fig.querySelector('.sv-in');
    this.cur = fig.querySelector('.cur');
    this.ring = fig.querySelector('.ring');
    var r = JSON.parse(fig.dataset.roteiro);
    this.passos = r.passos;
    this.parado = r.parado || r.passos;
    this.pausa = r.pausa == null ? 2.8 : r.pausa;
    this.vezes = +fig.dataset.vezes || 1;
    this.run = 0;
    this.flags = new Set();
    this.hot = null;
    var all = this.all = Array.prototype.slice.call(this.inn.querySelectorAll('*'));
    this.reage = all.filter(function (e) { return e.dataset.on; }).map(function (e) {
      return [e, words(e.dataset.on).map(function (p) { return p.split(':'); })];
    });
    this.quando = all.filter(function (e) { return e.dataset.quando; }).map(function (e) { return [e, words(e.dataset.quando)]; });
    this.textos = all.filter(function (e) { return e.dataset.texto; });
    this.numeros = all.filter(function (e) { return e.dataset.ate; });
    this.reset();
    this.size();
  }

  Cena.prototype = {
    size: function () {
      this.k = this.fig.clientWidth / parseFloat(this.fig.style.getPropertyValue('--cw')) || .5;
      this.inn.style.setProperty('--k', this.k);
    },
    named: function (n) {
      return this.all.filter(function (e) { return words(e.dataset.n).indexOf(n) >= 0; });
    },

    // Estado
    paint: function () {
      var f = this.flags;
      this.reage.forEach(function (x) { x[1].forEach(function (p) { x[0].classList.toggle(p[1], p[0][0] === '!' ? !f.has(p[0].slice(1)) : f.has(p[0])); }); });
      this.quando.forEach(function (x) {
        x[0].hidden = !x[1].every(function (m) { return m[0] === '!' ? !f.has(m.slice(1)) : f.has(m); });
      });
    },
    on: function (l) { var f = this.flags; list(l).forEach(function (m) { f.add(m); }); this.paint(); },
    off: function (l) { var f = this.flags; list(l).forEach(function (m) { f.delete(m); }); this.paint(); },
    // O texto ocupa o lugar inteiro desde o começo: o que falta fica invisível, e nada pula de linha enquanto escreve.
    write: function (el, n) {
      var parts = el.dataset.por === 'palavra' ? el.dataset.texto.match(/\S+\s*/g) : Array.from(el.dataset.texto);
      if (!el.firstChild || !el.firstChild.tagName) {
        el.textContent = '';
        el.appendChild(document.createElement('span')); el.appendChild(document.createElement('span'));
        el.lastChild.className = 'falta';
      }
      el.firstChild.textContent = parts.slice(0, n).join('');
      el.lastChild.textContent = parts.slice(n).join('');
      el.classList.toggle('vazio', n <= 0);
      return parts.length;
    },
    number: function (el, x) {
      var d = el.dataset, c = +d.casas || 0, de = +d.de, v = de + (+d.ate - de) * x;
      var s = v.toLocaleString(document.documentElement.lang || 'en', { minimumFractionDigits: c, maximumFractionDigits: c });
      el.textContent = (d.modelo || '{}').replace('{}', s);
    },
    hover: function (el) {
      if (el) el = el.closest('[data-hover]') || el;
      if (this.hot === el) return;
      if (this.hot) this.hot.classList.remove('hot', 'press');
      this.hot = el || null;
      if (el) el.classList.add('hot');
    },

    // Volta ao começo sem nenhuma transição, com o cursor escondido no meio da cena.
    reset: function () {
      var c = this;
      c.inn.classList.add('corte');
      c.flags.clear(); c.paint(); c.hover(null); c.alvo = null;
      c.textos.forEach(function (e) { c.write(e, 0); });
      c.numeros.forEach(function (e) { c.number(e, 0); });
      c.inn.classList.remove('com-cursor');
      if (c.cur) {
        c.cur.classList.remove('down');
        c.place(c.inn.offsetWidth * .56, c.inn.offsetHeight * .72);
      }
      void c.inn.offsetWidth;
      c.inn.classList.remove('corte');
    },
    // Do fim para o começo: uma cópia parada do último quadro some por cima da cena já no começo, então o fundo do figure
    // nunca aparece.
    volta: function () {
      var c = this, foto = c.inn.cloneNode(true);
      foto.classList.add('corte');
      c.inn.after(foto);
      c.reset();
      foto.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 200, easing: 'ease', fill: 'forwards' }).onfinish = function () { foto.remove(); };
    },
    // O resultado, sem animação nem cursor: Reduzir Movimento e fotos.
    still: function () {
      var c = this;
      c.stop(); c.reset();
      c.inn.classList.add('corte');
      c.parado.forEach(function (p) {
        if (p[0] === 'on' || p[0] === 'off') c[p[0]](p[1]);
        else if (p[0] === 'type') c.named(p[1]).forEach(function (e) { c.write(e, 1e6); });
        else if (p[0] === 'count') c.named(p[1]).forEach(function (e) { c.number(e, 1); });
      });
      void c.inn.offsetWidth;
      c.inn.classList.remove('corte');
    },

    // Tempo. Cada volta tem um número: quando ele muda, tudo que estava esperando para.
    rest: function (ms) {
      var c = this, run = c.run;
      return new Promise(function (ok, no) { setTimeout(function () { c.run === run ? ok() : no(STOP); }, ms); });
    },
    frame: function () {
      var c = this, run = c.run;
      return new Promise(function (ok, no) { requestAnimationFrame(function (t) { c.run === run ? ok(t) : no(STOP); }); });
    },

    // Cursor
    place: function (x, y) { this.cur.style.transform = 'translate(' + x + 'px,' + y + 'px)'; this.ponto = [x, y]; },
    center: function (el) {
      var a = el.getBoundingClientRect(), b = this.inn.getBoundingClientRect();
      return [(a.left + a.width / 2 - b.left) / this.k, (a.top + a.height / 2 - b.top) / this.k];
    },
    // Espera a peça parar (um painel que ainda desliza, uma linha que ainda entra) antes de o cursor sair.
    settled: async function (el) {
      var last = this.center(el), t0 = performance.now(), calmo = 0;
      while (calmo < 3 && performance.now() - t0 < 900) {
        await this.frame();
        var p = this.center(el);
        calmo = Math.abs(p[0] - last[0]) + Math.abs(p[1] - last[1]) < .3 ? calmo + 1 : 0;
        last = p;
      }
      return last;
    },
    go: async function (nome) {
      var el = this.named(nome)[0];
      if (!el) throw new Error('peça que não existe: ' + nome);
      var p = await this.settled(el);
      this.alvo = nome;
      this.inn.classList.add('com-cursor');
      this.place(p[0], p[1]);
      await this.rest(TRAVEL * .2);
      if (this.hot && !this.hot.contains(el)) this.hover(null);
      await this.rest(TRAVEL * .6);
      this.hover(el);
      await this.rest(TRAVEL * .2 + 80);
      return el;
    },
    click: async function (nome) {
      if (this.alvo !== nome || !this.inn.classList.contains('com-cursor')) await this.go(nome);
      var h = this.hot, r = this.ring;
      this.cur.classList.add('down');
      if (h) h.classList.add('press');
      r.style.left = this.ponto[0] + 'px'; r.style.top = this.ponto[1] + 'px';
      r.classList.remove('bate'); void r.offsetWidth; r.classList.add('bate');
      await this.rest(140);
      this.cur.classList.remove('down');
      if (h) h.classList.remove('press');
    },

    step: async function (p) {
      var c = this, i, els;
      switch (p[0]) {
        case 'wait': return c.rest(p[1] * 1000);
        case 'move': return c.go(p[1]);
        case 'click': return c.click(p[1]);
        case 'on': c.on(p[1]); return;
        case 'off': c.off(p[1]); return;
        case 'hideCursor': c.inn.classList.remove('com-cursor'); c.hover(null); c.alvo = null; return;
        case 'type':
          els = c.named(p[1]);
          var n = c.write(els[0], 0);
          for (i = 1; i <= n; i++) {
            els.forEach(function (e) { c.write(e, i); });
            // Letra a letra, no ritmo de quem digita: nunca duas iguais, e um respiro depois do espaço.
            var ritmo = els[0].dataset.por === 'palavra' ? 1 : .78 + .44 * ((Math.sin(i * 12.9898) * 43758.5453 % 1 + 1) % 1) + (els[0].dataset.texto[i - 1] === ' ' ? .35 : 0);
            await c.rest((p[2] || .045) * 1000 * ritmo);
          }
          return;
        case 'count':
          els = c.named(p[1]);
          (async function () {
            var t0 = performance.now(), ms = (p[2] || 1.2) * 1000, x = 0;
            while (x < 1) {
              await c.frame();
              x = Math.min(1, (performance.now() - t0) / ms);
              els.forEach(function (e) { c.number(e, 1 - Math.pow(1 - x, 3)); });
            }
          })().catch(function () {});
          return;
        default: throw new Error('passo que não existe: ' + p[0]);
      }
    },

    play: async function () {
      var c = this, denovo = c.acabou;
      c.acabou = false;
      c.fig.classList.remove('acabou');
      if (calm.matches) return c.still();
      c.stop();
      try {
        if (denovo) c.volta(); else c.reset();
        c.fig.classList.remove('parada');
        for (var volta = 1; ; volta++) {
          for (var i = 0; i < c.passos.length; i++) await c.step(c.passos[i]);
          if (volta >= c.vezes) {
            c.acabou = true; c.tocando = false;
            c.fig.classList.add('parada', 'acabou');
            c.fig.dispatchEvent(new CustomEvent('cena-fim', { bubbles: true }));
            return;
          }
          await c.rest(c.pausa * 1000);
          c.volta();
          await c.rest(300);
        }
      } catch (e) { if (e !== STOP) console.error(e); }
    },
    // Parada, nem o que se repete no CSS (o cursor de texto, o Pensando) continua gastando.
    stop: function () { this.run++; this.fig.classList.add('parada'); }
  };

  // Liga as cenas de um pedaço da página. Cada uma toca uma vez só, quando o quadro está inteiro na tela (ou enche a
  // tela, se for maior que ela). Se quase sumir antes do fim, para e começa de novo na próxima vez que estiver inteira.
  // O que as barras fixas da página cobrem, declarado no scroll-padding-top, não conta como tela.
  function ligar(raiz) {
    var cenas = Array.prototype.map.call((raiz || document).querySelectorAll('.sv[data-roteiro]'), function (f) {
      return f._cena || (f._cena = new Cena(f));
    });
    var inteiras = new Set();
    var comeca = function (c) { c.tocando = true; c.play(); };
    var toca = function (c) { if (!calm.matches && !c.tocando && !c.acabou && inteiras.has(c) && !document.hidden) comeca(c); };
    var para = function (c) { if (c.tocando) { c.tocando = false; c.stop(); } };
    var size = new ResizeObserver(function (es) { es.forEach(function (e) { e.target._cena.size(); }); });
    var topo = parseFloat(getComputedStyle(document.documentElement).scrollPaddingTop) || 0;
    var seen = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        var c = e.target._cena, tela = e.rootBounds ? e.rootBounds.height : innerHeight - topo;
        if (e.intersectionRatio >= .98 || e.intersectionRect.height >= Math.min(tela, e.boundingClientRect.height) * .95 && e.boundingClientRect.height > tela * .95) { inteiras.add(c); toca(c); }
        else {
          inteiras.delete(c);
          if (e.intersectionRatio <= .05) para(c);
        }
      });
    }, { rootMargin: -topo + 'px 0px 0px 0px', threshold: Array.from({ length: 101 }, function (_, i) { return i / 100; }) });
    cenas.forEach(function (c) {
      var b = c.fig.querySelector('.replay');
      if (b) b.addEventListener('click', function () { if (c.acabou) comeca(c); });
      if (calm.matches) c.still();
      size.observe(c.fig); seen.observe(c.fig);
    });
    document.addEventListener('visibilitychange', function () { cenas.forEach(document.hidden ? para : toca); });
    calm.addEventListener && calm.addEventListener('change', function () {
      cenas.forEach(function (c) { para(c); if (calm.matches) { c.acabou = false; c.fig.classList.remove('acabou'); c.still(); } else toca(c); });
    });
    return cenas;
  }

  window.SavannaCenas = { Cena: Cena, ligar: ligar };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', function () { ligar(); });
  else ligar();
})();
