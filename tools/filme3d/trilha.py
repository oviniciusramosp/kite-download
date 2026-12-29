# Trilha e efeitos do filme, sintetizados do zero (sem amostras de terceiros), no tempo das cenas do roteiro.json.
# 120 BPM: toda cena começa numa batida. Uso: python3 trilha.py saida.wav
import sys, os, json, wave, numpy as np
R = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'roteiro.json'))); T0, t = {}, 0
for c in R['cenas']: T0[c['id']] = t; t += c['dur'] - R['passagem']
D = t + R['passagem']; SR = 48000; N = int(SR * D); rng = np.random.default_rng(4); f = lambda m: 440 * 2 ** ((m - 69) / 12)
mus, sfx, eco = (np.zeros((N + 4 * SR, 2)) for _ in range(3))

def poe(bus, sig, st, g=1.0, pan=.5, e=0.0):
    s = int(st * SR)
    if s < 0 or s >= N: return
    n = min(len(sig), len(bus) - s); x = np.stack([sig[:n] * np.cos(pan * np.pi / 2), sig[:n] * np.sin(pan * np.pi / 2)], 1) * g * 1.41
    bus[s:s + n] += x
    if e: eco[s:s + n] += x * e
def T(d): return np.arange(int(d * SR)) / SR
def filtra(x, a, b):
    X = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(X * (1 / (1 + (a / np.maximum(q, 1)) ** 4)) * (1 / (1 + (q / b) ** 4)), len(x))
def marimba(m, d=.7): tt = T(d); w = 2 * np.pi * f(m) * tt; return (np.sin(w) * np.exp(-tt * 7) + .35 * np.sin(3.93 * w) * np.exp(-tt * 22) + .1 * np.sin(9.2 * w) * np.exp(-tt * 45)) * np.minimum(1, tt * 900)
def caixinha(m, d=1.2): tt = T(d); w = 2 * np.pi * f(m) * tt; return (np.sin(w) + .5 * np.sin(2.01 * w) * np.exp(-tt * 3) + .25 * np.sin(5.4 * w) * np.exp(-tt * 12)) * np.exp(-tt * 5) * np.minimum(1, tt * 1500)
def baixo(m, d=.42): tt = T(d); w = 2 * np.pi * f(m) * tt; return np.tanh(1.6 * (np.sin(w) + .4 * np.sin(2 * w) + .15 * np.sin(3 * w))) * np.exp(-tt * 4) * np.minimum(1, tt * 300) * np.minimum(1, (d - tt) * 60)
def bumbo(): tt = T(.34); return np.sin(2 * np.pi * np.cumsum(48 + 110 * np.exp(-tt * 38)) / SR) * np.exp(-tt * 11)
def palma(): tt = T(.2); return filtra(rng.standard_normal(len(tt)), 900, 6500) * (np.exp(-tt * 30) + .6 * np.exp(-np.abs(tt - .012) * 300))
def chimbal(): tt = T(.06); return filtra(rng.standard_normal(len(tt)), 7000, 16000) * np.exp(-tt * 70)
def pop(a=320, b=900, d=.13): tt = T(d); return np.sin(2 * np.pi * np.cumsum(a + (b - a) * (tt / d) ** .5) / SR) * np.exp(-tt * 22) * np.minimum(1, tt * 1200)
def baque(fr=120): tt = T(.22); return (np.sin(2 * np.pi * np.cumsum(fr * (.55 + .45 * np.exp(-tt * 40))) / SR) + .25 * filtra(rng.standard_normal(len(tt)), 300, 2500) * np.exp(-tt * 50)) * np.exp(-tt * 19)
def vento(d=.7, a=300, b=5200, pico=.6):
    tt = T(d); n = rng.standard_normal(len(tt)); k = tt / d; e = np.where(k < pico, (k / pico) ** 2, ((1 - k) / (1 - pico)) ** 1.5); out = np.zeros(len(tt))
    for i in range(6): c = a * (b / a) ** (i / 5); out += filtra(n, c * .7, c * 1.4) * np.exp(-((k / pico * 5 - i) ** 2) / 2.2)
    return out * e
def gelo(m): tt = T(.6); return sum(np.sin(2 * np.pi * f(m) * r * tt) * np.exp(-tt * q) for r, q in ((1, 9), (2.76, 14), (5.4, 22))) * .4 + .5 * filtra(rng.standard_normal(len(tt)), 5000, 15000) * np.exp(-tt * 45)
def sino(m): tt = T(1.6); return sum(a * np.sin(2 * np.pi * f(m) * r * tt) * np.exp(-tt * q) for r, a, q in ((1, 1, 3), (2, .4, 5), (3.01, .2, 8)))
def tecla(): tt = T(.03); return filtra(rng.standard_normal(len(tt)), 1500, 7000) * np.exp(-tt * 190)
def clique(): tt = T(.06); return (np.sin(2 * np.pi * 1900 * tt) * .5 + np.sin(2 * np.pi * 900 * tt)) * np.exp(-tt * 85)

# ---------- música ----------
ini, fim = T0['savanna'], T0['fim']
# Começo: caixinha de música cada vez mais bagunçada, até a agulha.
mel = [76, 79, 84, 79, 77, 81, 84, 81, 76, 79, 83, 79, 74, 77, 83, 86]
for i in range(17):
    st = i * .25; k = i / 16; poe(mus, caixinha(mel[i % 16] + rng.normal(0, .25) * k), st + rng.normal(0, .02) * k, .1, .35 + .3 * rng.random(), .4)
    if i > 7: poe(mus, caixinha(mel[(i * 5) % 16] + 1 + rng.normal(0, .5)), st + .125, .07 * k, rng.random(), .4)
AC = [(48, [64, 67, 71, 74]), (45, [64, 67, 69, 72]), (41, [65, 69, 72, 76]), (43, [62, 67, 71, 74])]  # C, Am, F, G
rif = [0, None, 2, 1, None, 3, 2, None]
for i in range(int((fim - ini) / .25)):
    st = ini + i * .25; b, ac = AC[(i // 8) % 4]; q = rif[i % 8]
    if q is not None: poe(mus, marimba(ac[q] + 12 * ((i // 32) % 2 and i % 8 == 5)), st, .13, .32 + .36 * (i % 3) / 2, .3)
    if i % 8 in (0, 3, 6): poe(mus, baixo(b - 12 if i % 8 != 6 else b - 5), st, .15)
    # Na cena da memória a música respira, como a noite gelada.
    frio = T0['memoria'] <= st < T0['memoria'] + 2.0
    if not frio:
        if i % 4 == 0 and st >= ini + .9: poe(mus, bumbo(), st, .34)
        if i % 8 == 4: poe(mus, palma(), st, .085, .5, .15)
        if i % 2 == 1: poe(mus, chimbal(), st, .03 + .015 * (i % 4 == 3), .62)
for b in range(int((fim - ini) / 2)):
    st = ini + b * 2; tt = T(2.5); sig = sum(np.sin(2 * np.pi * f(m - 12) * (1 + e) * tt + rng.random() * 6) for m in AC[b % 4][1] for e in (-.003, .003)); poe(mus, sig * np.minimum(1, tt * 3) * np.minimum(1, (2.5 - tt) * 2), st, .009, .5, .3)
# Final: acorde aberto e a melodia do nome.
for i, m in enumerate((36, 48, 55, 60, 64, 67, 71, 76)): poe(mus, sino(m), fim + .5 + i * .03, .07, .2 + .09 * i, .5)
for i, m in enumerate((67, 72, 76, 79, 84)): poe(mus, marimba(m, 1.2), fim + 1.0 + i * .125, .15, .3 + .1 * i, .5)
for st, ac in ((fim + 2.5, (41, 53, 60, 65, 69)), (fim + 3.5, (43, 55, 62, 67, 71)), (fim + 4.5, (36, 48, 60, 64, 67, 72))):
    for i, m in enumerate(ac): poe(mus, sino(m), st + i * .02, .06, .25 + .1 * i, .5)
poe(mus, bumbo(), fim + .5, .4); poe(mus, bumbo(), fim + 4.5, .3)

# ---------- efeitos ----------
E = lambda c, x: T0[c] + x
for i in range(1, len(R['cenas'])):
    c = R['cenas'][i]['id']; poe(sfx, vento(.75, 350, 4200, .55), T0[c] - .12, .17, .5, .15)
for i in range(34): poe(sfx, baque(rng.uniform(85, 210)), .95 + 3.1 * (i / 34) ** .8, .09 + .07 * rng.random(), rng.uniform(.15, .85))
for i in range(9): poe(sfx, pop(rng.uniform(500, 900), rng.uniform(1100, 1700), .09), 1.1 + i * .34, .05, rng.random())
poe(sfx, vento(.6, 200, 7000, .75), 3.75, .4); poe(sfx, baque(60), 4.25, .6)
for i in range(5): poe(sfx, vento(.36, 300, 3000, .5), 4.25 + i * .33, .22 * .72 ** i, .2 + .6 * (i % 2))
for i in range(14): poe(sfx, baque(rng.uniform(140, 330)), 4.27 + i * .045, .13, rng.random())
poe(sfx, vento(.5, 500, 6000, .8), E('savanna', .1), .15); poe(sfx, baque(95), E('savanna', .6), .45)
for i in range(16): poe(sfx, clique(), E('savanna', .65 + .055 * i ** 1.25), .06 * (1 - i / 22), .5)
poe(sfx, sino(84), E('savanna', .65), .05, .5, .6)
for i in range(4): poe(sfx, pop(260 + 60 * i, 700 + 90 * i), E('motor', .8 + .38 * i), .15, (.2, .8)[i % 2]); poe(sfx, baque(170), E('motor', .95 + .38 * i), .22, (.25, .75)[i % 2])
tt = T(4.6); poe(sfx, filtra(rng.standard_normal(len(tt)), 180, 900) * (.4 + .6 * np.sin(2 * np.pi * np.cumsum(3 + 3.2 * tt) / SR) ** 2) * np.minimum(1, tt) * np.minimum(1, 4.6 - tt), E('motor', .1), .05)
for c in ('ia', 'meet'): poe(sfx, vento(.5, 200, 1800, .6), E(c, .05), .16); poe(sfx, pop(180, 420, .2), E(c, .3), .16)
for i, m in enumerate((79, 84, 88)): poe(sfx, sino(m), E('ia', 1.7 + i * .09), .035, .7, .7)
def tempo(c, ms): u = next(iter(next(x for x in R['cenas'] if x['id'] == c)['ui'].values())); return T0[c] + (ms / 1000 - u['de']) / u['vel']
poe(sfx, clique(), tempo('ia', 1500), .13, .6)
for i in range(19): poe(sfx, tecla(), tempo('ia', 3350 + 45 * i), .1 + .05 * rng.random(), .62)
for i in range(8):
    a = 1.35 + .3 * (i % 4 + i // 4 * .5); poe(sfx, gelo(84 + (i * 3) % 8), E('memoria', a), .1, .15 + .4 * (i % 4) / 3, .5); poe(sfx, pop(420, 1100, .16), E('memoria', a + .15), .07, .3); poe(sfx, sino(72 + (0, 4, 7, 11, 12, 16, 19, 24)[i]), E('memoria', a + .98), .045, .78, .5)
for i in range(3): poe(sfx, pop(240 + 70 * i, 620 + 100 * i, .16), E('dia', .15 + .28 * i), .17, .2 + .3 * i); poe(sfx, marimba(79 + (0, 4, 7)[i], .5), E('dia', 1.3 + .5 * i), .16, .5, .3)
for k in range(4): x = T(.42); poe(sfx, filtra(rng.standard_normal(len(x)), 2500, 7000) * (.5 + .5 * np.sin(2 * np.pi * 9 * x)) * np.sin(np.pi * x / .42), E('dia', 1.42 + k * .5), .03, .82)
for i in range(3): poe(sfx, pop(300 + 80 * i, 760 + 120 * i, .15), E('meet', 1.0 + 1.5 * i), .17, (.15, .85, .15)[i])
poe(sfx, clique(), E('meet', 3.87), .16, .7); poe(sfx, vento(.12, 1500, 7000, .3), E('meet', 3.9), .1, .7)
# As bolinhas da faixa: cada uma toca uma nota quando o mouse chega nela (as mesmas contas da cena).
poe(sfx, pop(180, 420, .2), E('bolinhas', .1), .16); poe(sfx, vento(3.0, 300, 2400, .5), E('bolinhas', .8), .05)
_u = lambda t: (lambda k: -56 + (220 + 112) * (.5 * k * k * (3 - 2 * k) + .5 * k))(min(1, max(0, (t - .65) / 3.2)))
for i in range(6):
    a = next(k / 100 for k in range(65, 400) if _u(k / 100) >= (24 if i == 0 else 24 + 11 + 30 * i - 8)); poe(sfx, marimba((72, 74, 76, 79, 81, 84)[i], .9), E('bolinhas', a), .22, .15 + .14 * i, .45); poe(sfx, pop(300 + 60 * i, 640 + 110 * i, .11), E('bolinhas', a), .13, .15 + .14 * i)
poe(sfx, pop(640, 260, .16), E('bolinhas', next(k / 100 for k in range(65, 400) if _u(k / 100) >= 220)), .13, .6)
for i in range(3): poe(sfx, pop(200 + 50 * i, 560 + 80 * i, .18), E('perfis', .1 + .16 * i), .16, .2 + .3 * i)
for k, i in enumerate((1, 0, 2, 0, 1, 2)):
    a = 1.0 + k * .62; p = (.2, .5, .8)[i]; poe(sfx, pop(260, 520, .1), E('perfis', a + .42), .11, p); poe(sfx, pop(300, 620, .1), E('perfis', a + .79), .11, p); poe(sfx, marimba((72, 76, 79)[i], .9), E('perfis', a + 1.0), .17, p, .4)
poe(sfx, vento(.8, 400, 3500, .5), E('depois', .3), .1, .25); poe(sfx, sino(84), E('depois', 1.2), .07, .25, .6); poe(sfx, sino(91), E('depois', 1.28), .05, .25, .6)
poe(sfx, marimba(84, .5), E('depois', 1.5), .15, .75, .3); poe(sfx, vento(.3, 500, 6000, .7), E('depois', 1.98), .2, .75); poe(sfx, pop(500, 1500, .12), E('depois', 2.3), .2, .75)
for i in range(10): poe(sfx, sino(rng.integers(88, 100)), E('depois', 2.32 + i * .05), .012, rng.uniform(.55, .95), .6)
poe(sfx, pop(220, 560, .2), E('pedir', .1), .17)
for i in range(42): poe(sfx, tecla(), E('pedir', .8 + 1.5 * i / 42), .1 + .06 * rng.random(), .45)
for i in range(5): poe(sfx, clique(), E('pedir', 3.0 + .22 * i), .2, .15 + .17 * i); poe(sfx, marimba((72, 74, 76, 79, 84)[i], .7), E('pedir', 3.05 + .22 * i), .18, .15 + .17 * i, .4)
poe(sfx, baque(80), E('fim', .5), .5)
for i in range(20): poe(sfx, clique(), E('fim', .55 + .05 * i ** 1.3), .05 * (1 - i / 26), .5)

n = int(1.9 * SR); ir = rng.standard_normal((n, 2)) * np.exp(-np.arange(n) / SR * 3.4)[:, None]; M = 1 << int(np.ceil(np.log2(len(eco) + n)))
rev = np.fft.irfft(np.fft.rfft(eco, M, 0) * np.fft.rfft(ir, M, 0), M, 0)[:len(eco)]; rev *= .5 * np.abs(eco).max() / np.abs(rev).max()
x = (mus + sfx * .9 + rev)[:N]; q = int(1.3 * SR); x[-q:] *= np.linspace(1, 0, q)[:, None] ** 1.5; x[:480] *= np.linspace(0, 1, 480)[:, None]
x = np.tanh(x / np.percentile(np.abs(x), 99.7) * .75); x *= .89 / np.abs(x).max()
with wave.open(sys.argv[1], 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype('<i2').tobytes())
print('trilha', round(D, 2), 's')
