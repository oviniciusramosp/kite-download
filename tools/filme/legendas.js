// As legendas do filme (WebVTT), das falas e dos tempos da narração. Uso: node legendas.js <en|pt> > film-en.vtt
const T = require('./tempos')(process.argv[2] || 'en');
const h = s => new Date(Math.round(s * 1000)).toISOString().slice(11, 23);
console.log('WEBVTT\n\n' + Object.values(T.falas).map(f => `${h(f.a)} --> ${h(f.b + .15)}\n${f.texto}\n`).join('\n'));
