# O som do filme: a trilha e os efeitos (sintetizados aqui, sem amostras de terceiros) e a narração por cima.
# A trilha abaixa sozinha enquanto a voz fala.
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

# ---- Trilha: um colchão morno, uma kalimba e uma batida leve do meio do dia até anoitecer ----
batida = 60 / 100; compasso = 4 * batida
ACORDES = [[50, 57, 62, 64, 66], [47, 54, 57, 62, 66], [43, 50, 57, 59, 62], [45, 52, 57, 62, 64]]
def kalimba(m, d=1.6):
    t = np.arange(int(d * SR)) / SR; f = nota(m)
    x = np.sin(2 * np.pi * f * t) * np.exp(-t * 3.4) + .22 * np.sin(2 * np.pi * f * 2 * t) * np.exp(-t * 6) + .16 * np.sin(2 * np.pi * f * 5.42 * t) * np.exp(-t * 26)
    return x * np.minimum(1, t * 700)
for b in range(int(np.ceil(D / compasso))):
    n = int((compasso + 1.2) * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for k, m in enumerate(ACORDES[b % 4]):
        for h, a in ((1, 1), (2, .3), (3, .1)):
            for det in (-.0025, .0025):
                x += a * np.sin(2 * np.pi * nota(m) * h * (1 + det) * t + rng.random() * 6.28) / (1 + k * .15)
    poe(musica, b * compasso, x * rampa(n, .9, 1.4), g=.02)
PADRAO = [0, 2, 4, 1, 3, 2, 4, 3]
comeca, anoitece = C['marca']['a'] + 1, C['fim']['a']
for i in range(int(D / (batida / 2))):
    t = i * batida / 2
    if t > anoitece - .3: break
    if t < comeca and i % 4: continue
    if i % 8 in (3, 6) and rng.random() < .45: continue
    m = ACORDES[int(t / compasso) % 4][PADRAO[i % 8]] + (24 if i % 16 in (4, 14) else 12)
    poe(musica, t, kalimba(m), .5 + .28 * np.sin(i * .7), .085 if t >= comeca else .06)
for i in range(int(D / batida)):
    t = i * batida
    if t < C['janela']['a'] or t > C['pedido']['a']: continue
    if i % 2 == 0:
        q = np.arange(int(.45 * SR)) / SR
        poe(musica, t, np.sin(2 * np.pi * np.cumsum(46 + 60 * np.exp(-q * 32)) / SR) * np.exp(-q * 9), g=.2)
    for k, g in ((0, .012), (.5, .02)):  # chocalho
        r = np.diff(rng.standard_normal(int(.09 * SR)), prepend=0); q = np.arange(len(r)) / SR
        poe(musica, t + k * batida, r * np.minimum(1, q * 120) * np.exp(-q * 45), .62, g)
q = np.arange(N - int((anoitece + .45) * SR)) / SR
for k, m in enumerate((38, 50, 57, 62, 66, 69, 74)):
    poe(musica, anoitece + .45 + k * .05, np.sin(2 * np.pi * nota(m) * q) * np.exp(-q * .6) * np.minimum(1, q * 30), g=.06)
    if m > 50: poe(musica, anoitece + .45 + k * .09, kalimba(m + 12, 3), .3 + k * .06, .09)
ir = rng.standard_normal(int(2.2 * SR)) * np.exp(-np.arange(int(2.2 * SR)) / SR * 2.8); ir /= np.abs(ir).sum() / 6
M = 1 << int(np.ceil(np.log2(N + len(ir))))
def eco(x, g):
    for c in (0, 1): x[:, c] += g * np.fft.irfft(np.fft.rfft(x[:, c], M) * np.fft.rfft(ir, M), M)[:N]
eco(musica, .32)

# ---- Efeitos: baixos, só para o olho achar o clique ----
def ruido(d, f0, f1):
    n = int(d * SR); x = rng.standard_normal(n); y = np.zeros(n); a = 0.0; k = 1 - np.exp(-2 * np.pi * np.linspace(f0, f1, n) / SR)
    for i in range(n): a += k[i] * (x[i] - a); y[i] = a
    return y * np.sin(np.linspace(0, np.pi, n)) ** 2
def tom(f0, f1, d, c): q = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * np.cumsum(np.linspace(f0, f1, len(q))) / SR) * np.exp(-q * c) * np.minimum(1, q * 900)
estalo = lambda c: np.diff(rng.standard_normal(int(.02 * SR)), prepend=0) * np.exp(-np.arange(int(.02 * SR)) / SR * c)
SOM = {'clique': lambda: (np.concatenate([estalo(420), np.zeros(int(.06 * SR)), estalo(600) * .5]), .11), 'tique': lambda: (estalo(700), .05),
       'tecla': lambda: (np.concatenate([estalo(260), np.zeros(200)]) + .0, .12), 'pop': lambda: (tom(420, 760, .14, 26), .07), 'sobe': lambda: (ruido(.7, 300, 2600), .16),
       'passa': lambda: (ruido(.55, 2200, 500), .16), 'desce': lambda: (tom(880, 330, .5, 7), .045), 'foto': lambda: (np.concatenate([estalo(180), np.zeros(int(.05 * SR)), estalo(240)]), .14),
       'tranca': lambda: (np.concatenate([tom(200, 140, .07, 40), tom(300, 260, .09, 40)]), .12), 'brilho': lambda: (kalimba(86) + np.pad(kalimba(90), (2600, 0))[:int(1.6 * SR)] + np.pad(kalimba(93), (5200, 0))[:int(1.6 * SR)], .035)}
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
musica *= .085 / np.sqrt((musica ** 2).mean())

x = musica + efeitos + voz
x[:int(.2 * SR)] *= np.linspace(0, 1, int(.2 * SR))[:, None]; x[-int(1.4 * SR):] *= np.linspace(1, 0, int(1.4 * SR))[:, None] ** 1.5
x = np.tanh(x * 1.1) / 1.1
with wave.open(saida + '.bruto.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', saida + '.bruto.wav', '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-ar', str(SR), saida], check=True)
os.remove(saida + '.bruto.wav')
print('ok', saida, f'{D:.1f} s')
