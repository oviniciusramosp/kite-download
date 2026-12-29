# A trilha do filme, sintetizada do zero (sem amostras de terceiros): piano macio, cordas ao fundo e um pulso leve a
# 120 BPM, com o tempo 1 na chegada da janela (4,2 s). Os efeitos saem do que acontece na tela (gravar.js ... eventos).
# Uso: python3 trilha.py <eventos.json> <saida.wav>
import sys, json, wave, numpy as np
R = json.load(open(sys.argv[1])); D, EV = R['duracao'], R['eventos']; SR = 48000; N = int(SR * D); rng = np.random.default_rng(7)
f = lambda m: 440 * 2 ** ((m - 69) / 12)
mus, sfx, eco = (np.zeros((N + 6 * SR, 2)) for _ in range(3))
def T(d): return np.arange(int(d * SR)) / SR
def poe(bus, x, st, g=1., pan=.5, e=0.):
    s = int(st * SR)
    if s < 0 or s >= N: return
    y = np.stack([x * np.cos(pan * np.pi / 2), x * np.sin(pan * np.pi / 2)], 1) * g * 1.41; n = min(len(y), len(bus) - s); bus[s:s + n] += y[:n]
    if e: eco[s:s + n] += y[:n] * e
def filtra(x, a, b):
    X = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(X / np.sqrt(1 + (a / np.maximum(q, 1)) ** 6) / np.sqrt(1 + (q / b) ** 6), len(x))
def piano(m, d=2.4, forca=1.):
    """Piano de feltro: poucos harmônicos, que morrem mais cedo quanto mais agudos, e o som abafado do martelo."""
    t = T(d); h = f(m); s = sum(a * forca ** (n * .35) * np.sin(2 * np.pi * h * n * np.sqrt(1 + 4e-4 * n * n) * t + n) * np.exp(-t * (1.5 + .9 * n) * (h / 260) ** .35) for n, a in enumerate((1, .42, .2, .1, .045, .02), 1) if h * n < 9000)
    b = filtra(rng.standard_normal(int(.05 * SR)), 150, 900) * np.exp(-T(.05) * 90); s[:len(b)] += b * .35
    return s * np.minimum(1, t * 260) * np.minimum(1, (d - t) * 12)
def cordas(ms, d, brilho=1500):
    t = T(d); s = np.zeros(len(t))
    for m in ms:
        for det in (-.0035, -.0012, .0014, .0037):
            fase = f(m) * (1 + det) * t + rng.random(); s += 2 * (fase % 1) - 1
    return filtra(s, 90, brilho) * np.clip(t / 1.1, 0, 1) ** 1.5 * np.clip((d - t) / 1.2, 0, 1)
def sub(m, d=.95): t = T(d); return (np.sin(2 * np.pi * f(m) * t) + .18 * np.sin(4 * np.pi * f(m) * t)) * np.minimum(1, t * 90) * np.exp(-t * 1.6) * np.minimum(1, (d - t) * 20)
def bumbo(): t = T(.3); return np.sin(2 * np.pi * np.cumsum(46 + 70 * np.exp(-t * 42)) / SR) * np.exp(-t * 13)
def estalo(): t = T(.16); n = rng.standard_normal(len(t)); return filtra(n, 1500, 5200) * np.exp(-t * 55) + .5 * np.sin(2 * np.pi * 1750 * t) * np.exp(-t * 85)
def chiado(): t = T(.05); return filtra(rng.standard_normal(len(t)), 8000, 15000) * np.exp(-t * 90)
def sopro(d=.9, pico=.45):
    t = T(d); n = rng.standard_normal(len(t)); k = t / d; e = np.where(k < pico, (k / pico) ** 2.2, ((1 - k) / (1 - pico)) ** 2)
    return sum(filtra(n, c * .7, c * 1.5) * np.exp(-((k / pico * 4 - i) ** 2) / 3) for i, c in enumerate((250, 480, 900, 1600, 2600))) * e
def gota(m, d=.5): t = T(d); return (np.sin(2 * np.pi * f(m) * t) + .3 * np.sin(2 * np.pi * f(m) * 2.76 * t) * np.exp(-t * 18)) * np.exp(-t * 9) * np.minimum(1, t * 900)
def bolha(a, b): t = T(.14); return np.sin(2 * np.pi * np.cumsum(a + (b - a) * (t / .14) ** .5) / SR) * np.exp(-t * 24) * np.minimum(1, t * 900)
def clique(): t = T(.05); return filtra(rng.standard_normal(len(t)), 900, 5000) * np.exp(-t * 260) * .9 + np.sin(2 * np.pi * 1250 * t) * np.exp(-t * 130) * .45
def tecla(c):
    """Uma tecla de verdade: o dedo bate (um estalo curto), a tecla chega ao fundo (o corpo, mais grave) e volta 70 a 100 ms
    depois, mais fraca. Cada letra tem o seu timbre, e o espaço é maior e mais grave. O zero é a batida no fundo."""
    esp = c == ' '; g = np.random.default_rng(ord(c)); tom = (.72 if esp else 1) * (1 + .16 * (g.random() - .5)) * (1 + .03 * rng.standard_normal())
    t = T(.17); y = np.zeros(len(t))
    def bate(st, forca, tom):
        n = np.arange(len(t) - int(st * SR)) / SR; q = np.zeros(len(n))
        for h, a, d in ((210, .55, 85), (460, .5, 120), (1180, .42, 210), (2350, .5, 330), (3900, .38, 480), (6100, .2, 700)):
            q += a * np.sin(2 * np.pi * h * tom * n + rng.random() * 6.28) * np.exp(-n * d)
        r = filtra(rng.standard_normal(len(n)), 1600, 9000); q += .55 * r * np.exp(-n * 420) + .1 * filtra(r, 400, 2500) * np.exp(-n * 60)
        y[int(st * SR):] += forca * q * np.minimum(1, n * 6000)
    bate(0, 1, tom); bate(.07 + .03 * rng.random(), .32, tom * 1.22)
    return y * np.minimum(1, (.17 - t) * 100)

# ---------- música: ré maior, um acorde a cada dois tempos fortes ----------
AC = [(38, (62, 66, 69, 76)), (35, (62, 66, 69, 74)), (43, (62, 67, 71, 74)), (45, (61, 64, 69, 76))]
A0, B, FIM = 4.2, .5, next(e['t'] for e in EV if e['tipo'] == 'final')
# A entrada: o acorde aberto do ícone e três notas do título.
for i, m in enumerate((50, 57, 62, 66, 69)): poe(mus, piano(m, 4.5), .37 + i * .035, .13, .3 + .1 * i, .5)
for i, m in enumerate((69, 74, 78)): poe(mus, piano(m, 3), 1.77 + i * .25, .1, .4 + .1 * i, .5)
poe(mus, cordas((50, 57, 62, 66), 4.4, 900), .2, .010, .5, .6)
# Onde a música respira: os títulos sozinhos na tela e a passagem pelos perfis.
calmo = lambda t: 7 <= t < 16.2 or 22.6 <= t < 24.7 or 43.6 <= t < 45.7 or 70.7 <= t
# Enquanto o mouse passa pelos perfis o piano para, para cada bolinha ter a sua nota. Na digitação a música abaixa.
perfis = [e['t'] for e in EV if e['tipo'] == 'perfil']; letras = [e['t'] for e in EV if e['tipo'] == 'tecla']
passando = lambda t: min(perfis) - .8 <= t < max(perfis) + .4
arp = (0, 2, 1, 3, 2, 1, 3, 2)
n = int(round((FIM - A0) / B))
for i in range(n):
    st = A0 + i * B; bx, ac = AC[(i // 4) % 4]; c = calmo(st); alto = 12 if (i // 16) % 2 else 0
    if i % 4 == 0:
        poe(mus, cordas([m - 12 for m in ac] + [ac[0]], 3.1, 900 if c else 1700), st - .25, .0095 if c else .0125, .5, .45)
        poe(mus, sub(bx, 1.7), st, .2 if c else .27)
        poe(mus, piano(bx + 12, 2.6), st, .1, .42, .3)
    elif i % 4 == 3 and not c: poe(mus, sub(bx + 7 if bx < 40 else bx - 5, .45), st, .16)
    for j in (0, 1):
        q = arp[(i * 2 + j) % 8]
        if c and j or passando(st): continue
        v = (.105 if (i * 2 + j) % 4 == 0 else .075) * (.8 if c else 1) * (1 + .12 * rng.standard_normal())
        poe(mus, piano(ac[q] + (alto if j else 0), 1.7, .9), st + j * B / 2 + rng.normal(0, .004), v, .3 + .4 * (q / 3), .38)
    if not c and st >= 5.2:
        if i % 2 == 0: poe(mus, bumbo(), st, .24)
        if i % 2 == 1: poe(mus, estalo(), st, .05, .56, .25)
        for j in (.25, .5, .75): poe(mus, chiado(), st + j * B, .016 if j != .5 else .026, .66)
for i, m in enumerate((26, 38, 50, 57, 62, 66, 69, 76, 78)): poe(mus, piano(m, 5, 1) if m > 40 else sub(m + 12, 3.5) * .7, FIM + i * .028, .14, .2 + .075 * i, .55)
poe(mus, cordas((50, 57, 62, 66, 69), 4.9, 1300), FIM - .2, .013, .5, .6)
for i, m in enumerate((74, 78, 81, 86)): poe(mus, piano(m, 3), FIM + .5 + i * .25, .08, .4 + .08 * i, .6)

# ---------- efeitos ----------
for e in EV:
    t, k = e['t'], e['tipo']
    if k == 'clique': poe(sfx, clique(), t, .2, .5, .06)
    elif k == 'tecla': poe(sfx, tecla(e['c']), t, .15 + .04 * rng.random(), .44 + .12 * rng.random(), .03)
    # As bolinhas dos perfis tocam uma escala conforme o mouse passa.
    elif k == 'perfil': poe(sfx, gota((74, 76, 78, 81, 83, 86)[e['i']]), t, .1 if e['volta'] else .24, .25 + .1 * e['i'], .3)
    elif k == 'janela': poe(sfx, sopro(1.1, .35), t, .05, .5, .2)
    elif k == 'passa': poe(sfx, sopro(1.0, .5), t - .1, .055, .6, .2)
    elif k == 'titulo': poe(sfx, sopro(.7, .3), t, .022, .5, .3)
    elif k == 'icone': poe(sfx, bolha(240, 520), t, .14, .5, .3)
    elif k == 'balao': poe(sfx, bolha(420, 860), t, .15, .62, .12)
    elif k == 'resposta': poe(sfx, bolha(620, 480), t, .13, .4, .15); poe(sfx, gota(81), t + .06, .07, .42, .4); poe(sfx, gota(86), t + .16, .07, .42, .4)
    elif k == 'marca':
        m = e['m']
        if m == 'flash': poe(sfx, clique(), t, .2, .5, .1); poe(sfx, filtra(clique()[::-1].copy(), 500, 6000), t + .05, .12, .5, .1)
        elif m in ('ligado', 'guardou'): poe(sfx, gota(81), t, .08, .5, .35); poe(sfx, gota(88), t + .08, .07, .55, .35)
        elif m == 'resposta': poe(sfx, gota(78), t, .06, .5, .4); poe(sfx, gota(85), t + .09, .06, .5, .4)
        # A digital: uma nota para cada parte lida, e as duas do acerto.
        elif m == 'lendo':
            for i in range(5): poe(sfx, gota(74 + (0, 2, 4, 7, 9)[i], .3), t + i * .22, .035, .5, .3)
        elif m == 'leu': poe(sfx, gota(83), t, .09, .5, .35); poe(sfx, gota(90), t + .09, .08, .5, .35)
        elif m == 'livre':
            for i, q in enumerate((90, 86, 83, 81, 78, 74)): poe(sfx, gota(q), t + i * .12, .05, .3 + .08 * i, .45)
        elif m in ('pessoal', 'trabalho', 'painel', 'menu', 'aberta', 'pede'): poe(sfx, sopro(.45, .35), t, .03, .4)

# Sala: resposta ao impulso de ruído que some, mais escura no fim.
t = T(2.6); ir = np.stack([filtra(rng.standard_normal(len(t)), 220, 5200) * np.exp(-t * 2.7) + filtra(rng.standard_normal(len(t)), 220, 1800) * np.exp(-t * 1.9) for _ in 'lr'], 1); ir[:int(.012 * SR)] = 0; ir /= np.sqrt((ir ** 2).sum(0))
M = len(eco) + len(ir); sala = np.fft.irfft(np.fft.rfft(eco, M, axis=0) * np.fft.rfft(ir, M, axis=0), M, axis=0)[:len(eco)]
baixa = np.interp(np.arange(len(mus)) / SR, [letras[0] - .5, letras[0] - .1, letras[-1] + .2, letras[-1] + .8], [1, .5, .5, 1])[:, None]
x = (mus * baixa + sfx + sala * .42)[:N]; x[-int(1.2 * SR):] *= np.linspace(1, 0, int(1.2 * SR))[:, None] ** 1.5
x = np.tanh(x / np.abs(x).max() * 1.25) * .84
w = wave.open(sys.argv[2], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype('<i2').tobytes()); w.close()
