// Um relógio que só anda quando o gravar.js manda: timers, quadros e animações do CSS seguem o tempo do filme, então
// cada quadro sai igual em qualquer máquina, por mais que ele demore para ser fotografado.
(() => {
  let agora = 0, fila = [], quadros = [], id = 1;
  const nasceu = new WeakMap(), respira = async () => { for (let i = 0; i < 16; i++) await null; };
  performance.now = () => agora;
  window.setTimeout = (f, ms) => { fila.push({ t: agora + (ms || 0), id, f }); return id++; };
  window.clearTimeout = n => { fila = fila.filter(x => x.id !== n); };
  window.requestAnimationFrame = f => { quadros.push(f); return id++; };
  // As cenas do site tocam quando aparecem na tela. Aqui quem manda tocar é o roteiro do filme.
  window.IntersectionObserver = class { observe() {} unobserve() {} disconnect() {} };
  const anima = () => {
    for (const a of document.getAnimations()) {
      if (!nasceu.has(a)) { nasceu.set(a, agora); a.pause(); }
      const t = agora - nasceu.get(a), fim = a.effect.getComputedTiming().endTime;
      if (t >= fim) a.finish(); else a.currentTime = t;
    }
  };
  window.passo = async ms => {
    for (;;) {
      fila.sort((a, b) => a.t - b.t || a.id - b.id);
      if (!fila.length || fila[0].t > ms) break;
      const x = fila.shift(); agora = Math.max(agora, x.t); x.f(); await respira();
    }
    agora = ms;
    const q = quadros; quadros = []; q.forEach(f => f(ms)); await respira();
    window.desenha(ms / 1000); await respira();
    anima();
  };
})();
