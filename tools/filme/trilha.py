# O som do filme: a trilha e os efeitos (sintetizados aqui, sem amostras de terceiros) e a narração por cima.
# A trilha segue a batida das cenas e abaixa sozinha enquanto a voz fala.
# Uso: python3 trilha.py <en|pt> <sons.json> <saida.wav>     (sons.json sai do "node render.js <idioma> --sons")
import json, os, subprocess, sys, wave
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
lang, sons, saida = sys.argv[1:4]
T = json.loads(subprocess.run(['node', os.path.join(AQUI, 'tempos.js'), lang], capture_output=True, text=True, check=True).stdout)
C, F, D = T['cenas'], T['falas'], T['dur']
SR = 48000; N = int(SR * D)
rng = np.random.default_rng(7)
nota = lambda n: 440 * 2 ** ((n - 69) / 12)
musica, efeitos, voz = (np.zeros((N, 2)) for _ in range(3))

def poe(faixa, t, x, pan=.5, g=1.0):
    s = int(t * SR); n = min(len(x), N - s)
    if n <= 0 or s < 0: return
    faixa[s:s + n, 0] += x[:n] * g * np.sqrt(1 - pan) * 1.414; faixa[s:s + n, 1] += x[:n] * g * np.sqrt(pan) * 1.414

def rampa(n, a, r):
    e = np.ones(n); A, B = min(n, int(a * SR)), min(n, int(r * SR))
    e[:A] = np.linspace(0, 1, A) ** 2; e[-B:] *= np.linspace(1, 0, B) ** 2
    return e

# ---- Trilha: eletrônica leve, na batida em que as cenas trocam. Entra aos poucos, abre no mosaico e termina num acorde ----
bt = T['batida']; compasso = 4 * bt
ACORDES = [[43, 55, 59, 62, 66, 69], [45, 57, 61, 64, 69, 71], [47, 54, 59, 62, 66, 69], [42, 54, 57, 61, 64, 69]]   # Gmaj9, Aadd9, Bm7, F#m7
marca, tudo, fim = C['marca']['a'], C['tudo']['a'], C['fim']['a']
def filtro(x, f):   # passa-baixa suave
    X = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(X / np.sqrt(1 + (q / f) ** 6), len(x))
def serra(f, t, n): return sum(np.sin(2 * np.pi * f * h * t + h) / h for h in range(1, n))
def pluck(m, d=.5, brilho=1.0):
    t = np.arange(int(d * SR)) / SR; f = nota(m)
    return sum(np.sin(2 * np.pi * f * h * t) / h ** 1.25 * np.exp(-t * (7 + h * 5 / brilho)) for h in range(1, 7)) * np.minimum(1, t * 500)
def acorde(t): return ACORDES[int((t - marca) / compasso) % 4]
bumbo = lambda: (lambda q: np.sin(2 * np.pi * np.cumsum(47 + 110 * np.exp(-q * 42)) / SR) * np.exp(-q * 7.5) + .25 * np.exp(-q * 400))(np.arange(int(.42 * SR)) / SR)
def palma():
    q = np.arange(int(.2 * SR)) / SR; r = rng.standard_normal(len(q)); r = r - filtro(r, 1100)
    return r * (np.exp(-q * 26) * .6 + sum(np.exp(-np.abs(q - k) * 420) * .5 for k in (0, .011, .023)))
def chiado(c): q = np.arange(int(.09 * SR)) / SR; r = rng.standard_normal(len(q)); return (r - filtro(r, 7000)) * np.exp(-q * c)
colchao, base, bateria = (np.zeros((N, 2)) for _ in range(3))
for b in range(-3, int((fim - marca) / compasso) + 1):
    t0 = marca + b * compasso
    if t0 + compasso <= 0 or t0 >= fim: continue
    n = int((compasso + .5) * SR); q = np.arange(n) / SR
    for lado, det in ((.18, -.0035), (.82, .0035)):
        x = sum(serra(nota(m) * (1 + det), q + m * .13, 9) for m in ACORDES[b % 4][1:]) * rampa(n, .06, .5)
        poe(colchao, max(0, t0), filtro(x, 520 if t0 < marca else 1500 if t0 < tudo else 3200), lado, .02 if t0 < marca else .034)
    if t0 >= marca:
        for k, d in ((0, .7), (1.5, .4), (2.5, .4), (3.5, .24)):
            q = np.arange(int(d * bt * 2 * SR)) / SR; f = nota(ACORDES[b % 4][0])
            poe(base, t0 + k * bt, np.tanh(1.6 * np.sin(2 * np.pi * f * q) + .3 * np.sin(4 * np.pi * f * q)) * rampa(len(q), .006, .06), g=.07)
# As pausas: os letreiros de cada recurso respiram sem bateria
pausas = [(C[c]['a'] - bt, C[c]['a'] + 2.6 * bt) for c in ('agir', 'apontar', 'reuniao')] + [(tudo - bt, tudo + bt), (fim - bt, D)]
livre = lambda t: not any(a <= t < z for a, z in pausas)
PADRAO = [1, 3, 5, 2, 4, 3, 5, 4, 1, 4, 2, 5, 3, 4, 2, 5]
for i in range(int(D / (bt / 2))):
    t = i * bt / 2
    if marca + compasso <= t < fim - .1 and i % 16 not in (7, 13):
        poe(musica, t, pluck(acorde(t)[PADRAO[i % 16]] + 12, brilho=1.0 if t < tudo else 1.7), .5 + .34 * np.sin(i * 1.3), .12 if livre(t) else .07)
        poe(musica, t + bt * .75, pluck(acorde(t)[PADRAO[i % 16]] + 12), .5 - .34 * np.sin(i * 1.3), .035)
    if t < C['agir']['a'] + 2 * bt or t >= fim: continue
    if livre(t):
        if i % 2 == 0: poe(bateria, t, bumbo(), g=.24)
        if i % 4 == 2: poe(bateria, t, palma(), .5, .1)
        poe(bateria, t, chiado(60 if i % 2 == 0 else 24), .6, .03 if i % 2 == 0 else .062)
        poe(bateria, t + bt / 4, chiado(80), .42, .022)
# O bumbo abre espaço no colchão e no baixo
bomba = np.ones(N)
for i in range(int(D / bt)):
    t = i * bt
    if t >= C['agir']['a'] + 2 * bt and livre(t):
        s = int(t * SR); m = min(int(.34 * SR), N - s); bomba[s:s + m] = np.minimum(bomba[s:s + m], .28 + .72 * np.linspace(0, 1, m) ** 1.5)
musica += (colchao + base) * bomba[:, None]
q = np.arange(N - int(fim * SR)) / SR
for k, m in enumerate((31, 43, 50, 55, 59, 62, 66, 69, 74)):
    poe(musica, fim, (np.sin(2 * np.pi * nota(m) * q) + .25 * np.sin(4 * np.pi * nota(m) * q)) * np.exp(-q * .55) * np.minimum(1, q * 40), .3 + k * .05, .075)
    if k > 2: poe(musica, fim + .5 + k * .125, pluck(m + 12, 1.4, 2), .25 + k * .06, .05)
ir = rng.standard_normal(int(2.2 * SR)) * np.exp(-np.arange(int(2.2 * SR)) / SR * 2.8); ir /= np.abs(ir).sum() / 6
M = 1 << int(np.ceil(np.log2(N + len(ir))))
def eco(x, g):
    for c in (0, 1): x[:, c] += g * np.fft.irfft(np.fft.rfft(x[:, c], M) * np.fft.rfft(ir, M), M)[:N]
eco(musica, .2); musica += bateria

# ---- Efeitos: baixos, só para o olho achar o clique ----
def ruido(d, f0, f1):
    n = int(d * SR); x = rng.standard_normal(n); y = np.zeros(n); a = 0.0; k = 1 - np.exp(-2 * np.pi * np.linspace(f0, f1, n) / SR)
    for i in range(n): a += k[i] * (x[i] - a); y[i] = a
    return y * np.sin(np.linspace(0, np.pi, n)) ** 2
def tom(f0, f1, d, c): q = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * np.cumsum(np.linspace(f0, f1, len(q))) / SR) * np.exp(-q * c) * np.minimum(1, q * 900)
estalo = lambda c: np.diff(rng.standard_normal(int(.02 * SR)), prepend=0) * np.exp(-np.arange(int(.02 * SR)) / SR * c)
sino = lambda *ms: sum(np.pad(pluck(m, 1.2, 2.2), (int(k * .07 * SR), 0))[:int(1.2 * SR)] for k, m in enumerate(ms))
grave = lambda d, f: (lambda q: np.sin(2 * np.pi * np.cumsum(f + 60 * np.exp(-q * 18)) / SR) * np.exp(-q * d) * np.minimum(1, q * 300))(np.arange(int(1.6 * SR)) / SR)
SOM = {'clique': lambda: (np.concatenate([estalo(420), np.zeros(int(.06 * SR)), estalo(600) * .5]), .12), 'tique': lambda: (estalo(700), .035),
       'toque': lambda: (tom(980, 700, .09, 48), .07), 'pop': lambda: (tom(420, 760, .14, 26), .06), 'sobe': lambda: (ruido(.9, 200, 2400), .1), 'passa': lambda: (ruido(.6, 2600, 400), .08),
       'sub': lambda: (grave(3.4, 44), .2), 'impacto': lambda: (grave(2.6, 38), .34), 'sucesso': lambda: (sino(78, 83, 90), .07), 'brilho': lambda: (sino(83, 86, 90, 95), .04)}
for s in json.load(open(sons)):
    x, g = SOM[s['tipo']](); poe(efeitos, s['t'], x, .5, g)
eco(efeitos, .12)

# ---- Narração ----
tem = False; fala = np.zeros(N)
for id_, f in F.items():
    arq = os.path.join(AQUI, 'voz', lang, id_ + '.wav')
    if not os.path.exists(arq): print('  sem voz:', id_); continue
    tem = True
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', arq, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, '<f4').astype(float)
    x *= .1 / np.sqrt((x[np.abs(x) > .02 * np.abs(x).max()] ** 2).mean())   # todas as falas no mesmo volume
    poe(voz, f['a'], x); s = int(f['a'] * SR); fala[max(0, s - int(.12 * SR)):s + len(x)] = 1
if tem:
    k = int(.35 * SR); ab = np.convolve(np.pad(fala, k)[::48], np.hanning(2 * k // 48) / np.hanning(2 * k // 48).sum(), 'same')
    baixa = np.interp(np.arange(N), np.arange(len(ab)) * 48 - k, ab)
    musica *= (1 - .5 * baixa)[:, None]; efeitos *= (1 - .35 * baixa)[:, None]
    voz *= 10 ** (-19 / 20) / np.sqrt((voz[fala > 0] ** 2).mean())
musica *= .1 / np.sqrt((musica ** 2).mean())

x = musica + efeitos + voz
x[:int(.2 * SR)] *= np.linspace(0, 1, int(.2 * SR))[:, None]; x[-int(1.4 * SR):] *= np.linspace(1, 0, int(1.4 * SR))[:, None] ** 1.5
x = np.tanh(x * 1.1) / 1.1
with wave.open(saida + '.bruto.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', saida + '.bruto.wav', '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-ar', str(SR), saida], check=True)
os.remove(saida + '.bruto.wav')
print('ok', saida, f'{D:.1f} s')
