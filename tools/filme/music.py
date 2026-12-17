# Trilha sintetizada para o vídeo (sem amostras de terceiros). Uso: python3 music.py saida.wav [duracao]
import sys, numpy as np, wave
out = sys.argv[1]; D = float(sys.argv[2]) if len(sys.argv) > 2 else 66.0
SR = 48000; N = int(SR * D); t = np.arange(N) / SR
rng = np.random.default_rng(7)
def f(n): return 440 * 2 ** ((n - 69) / 12)
BPM = 96; beat = 60 / BPM; bar = 4 * beat
chords = [[50, 57, 61, 64, 66], [47, 54, 57, 61, 62], [43, 50, 54, 57, 62], [45, 52, 57, 59, 64]]  # Dmaj9, Bm9, Gmaj7, Asus
L = np.zeros(N); R = np.zeros(N)
def env(n, a, r):
    e = np.ones(n); A = min(n, int(a * SR)); Rr = min(n, int(r * SR))
    e[:A] = np.linspace(0, 1, A) ** 2; e[-Rr:] *= np.linspace(1, 0, Rr) ** 2; return e
# pad
nb = int(np.ceil(D / bar)) + 1
for b in range(nb):
    s = int(b * bar * SR); n = int((bar + 1.2) * SR); e_ = min(N, s + n); n = e_ - s
    if n <= 0: break
    tt = np.arange(n) / SR; ch = chords[b % 4]; sig = np.zeros(n)
    for k, m in enumerate(ch):
        for h, a in [(1, 1), (2, .35), (3, .12), (4, .05)]:
            for det in (-.0025, .0025):
                sig += a * np.sin(2 * np.pi * f(m) * h * (1 + det) * tt + rng.random() * 6.28) / (1 + k * .15)
    sig *= env(n, .9, 1.4) * .018
    L[s:e_] += sig; R[s:e_] += np.roll(sig, 300)
# arpejo (a partir do 2º compasso)
step = beat / 2
for i in range(int(D / step)):
    st = i * step
    if st < bar * 1.5 or st > D - 6: continue
    b = int(st / bar); ch = chords[b % 4]; m = ch[[0, 2, 4, 3, 1, 3, 2, 4][i % 8]] + 12
    s = int(st * SR); n = int(1.2 * SR); e_ = min(N, s + n); n = e_ - s
    tt = np.arange(n) / SR
    p = (np.sin(2 * np.pi * f(m) * tt) + .3 * np.sin(2 * np.pi * f(m) * 2 * tt)) * np.exp(-tt * 5) * np.minimum(1, tt * 400)
    g = .05 * min(1, (st - bar * 1.5) / 6)
    pan = .5 + .35 * np.sin(i * .7)
    L[s:e_] += p * g * (1 - pan) * 2; R[s:e_] += p * g * pan * 2
# batida suave a partir de "Leve" (13.2 s) até o fim do "muito mais"
for i in range(int(D / beat)):
    st = i * beat
    if st < 13.2 or st > 60.5: continue
    s = int(st * SR); n = int(.5 * SR); e_ = min(N, s + n); n = e_ - s; tt = np.arange(n) / SR
    fr = 45 + 75 * np.exp(-tt * 30)
    k = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-tt * 9) * .22
    L[s:e_] += k; R[s:e_] += k
    if i % 2 == 1:  # chimbal
        n2 = int(.08 * SR); hn = rng.standard_normal(n2); hn = np.diff(hn, prepend=0) * np.exp(-np.arange(n2) / SR * 60) * .025
        L[s:s + n2] += hn * .7; R[s:s + n2] += hn
# acorde final
s = int(61 * SR); n = N - s; tt = np.arange(n) / SR; sig = np.zeros(n)
for m in [38, 50, 57, 61, 64, 69, 73]:
    sig += np.sin(2 * np.pi * f(m) * tt) * np.exp(-tt * .55)
sig *= np.minimum(1, tt * 8) * .05; L[s:] += sig; R[s:] += sig
# reverb
ir_n = int(2.4 * SR); ir = rng.standard_normal(ir_n) * np.exp(-np.arange(ir_n) / SR * 2.6); ir /= np.abs(ir).sum() / 6
def conv(x):
    M = 1 << int(np.ceil(np.log2(len(x) + ir_n))); return np.fft.irfft(np.fft.rfft(x, M) * np.fft.rfft(ir, M), M)[:len(x)]
L = L + .35 * conv(L); R = R + .35 * conv(R)
fade = np.ones(N); fn = int(1.5 * SR); fade[-fn:] = np.linspace(1, 0, fn); fade[:int(.3 * SR)] = np.linspace(0, 1, int(.3 * SR))
st = np.stack([L, R], 1) * fade[:, None]; st /= np.abs(st).max() / .89
with wave.open(out, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype('<i2').tobytes())
print('ok', out)
