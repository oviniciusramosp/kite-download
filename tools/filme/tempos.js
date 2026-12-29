// Os tempos do filme saem da narração: cada cena dura o que as falas dela pedem.
// Lê a duração de voz/<idioma>/<fala>.wav. Sem o áudio, estima pelo tamanho do texto, para conferir a animação antes da voz.
const fs = require('fs'), path = require('path');
const R = JSON.parse(fs.readFileSync(path.join(__dirname, 'roteiro.json'), 'utf8'));

function segundos(wav) {
  const b = fs.readFileSync(wav);
  let p = 12, taxa = 0;
  while (p < b.length) {
    const id = b.toString('latin1', p, p + 4), n = b.readUInt32LE(p + 4);
    if (id === 'fmt ') taxa = b.readUInt32LE(p + 16);
    if (id === 'data') return Math.min(n, b.length - p - 8) / taxa;
    p += 8 + n + (n % 2);
  }
  throw new Error('wav sem dados: ' + wav);
}

module.exports = function tempos(lang) {
  let t = 0;
  const cenas = {}, falas = {};
  for (const c of R.cenas) {
    const inicio = t;
    t += c.entrada;
    c.falas.forEach((id, i) => {
      const wav = path.join(__dirname, 'voz', lang, id + '.wav'), texto = R.falas[id][lang];
      const d = fs.existsSync(wav) ? segundos(wav) : texto.length / 15 + .3;
      if (i) t += c.folga;
      t = Math.max(t, inicio + ((c.em || {})[id] || 0));    // a fala espera a ação dela
      falas[id] = { a: t, b: t + d, texto };
      t += d;
    });
    // As cenas trocam sempre na batida da trilha.
    t = Math.ceil((Math.max(t + c.saida, inicio + c.minimo) - .001) / R.batida) * R.batida;
    cenas[c.id] = { a: inicio, b: t };
  }
  return { lang, batida: R.batida, dur: t, cenas, falas };
};
if (require.main === module) console.log(JSON.stringify(module.exports(process.argv[2] || 'en'), null, 1));
