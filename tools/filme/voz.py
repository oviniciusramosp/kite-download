# A narração em inglês (a em português é o voz-pt.py), com o Qwen3-TTS (Apache 2.0), rodando na máquina, sem conta nem chave.
# A voz não é de ninguém: foi criada por uma descrição (VOZES) e fica guardada em voz/ref-en.wav,
# e cada fala é dita por essa mesma voz. De algumas tomadas, fica a que o Whisper entende melhor.
#
# Preparo: python3 -m venv v && v/bin/pip install qwen-tts faster-whisper
# Uso:     v/bin/python voz.py en [tomadas] [fala,fala...]      voz.py criar en   cria outra voz
import difflib, json, os, re, sys
import librosa, numpy as np, soundfile as sf, torch

AQUI = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(os.path.join(AQUI, 'roteiro.json')))['falas']
LINGUA = {'en': 'English'}
VOZES = {
    'en': ('Meet Savanna, the Mac browser for people who live with AI. It has Chrome\'s habits, on Safari\'s engine.',
           'Native American English female narrator, about 32 years old. Warm, close and confident voice, conversational pace, clear diction, '
           'a light smile. Clean, dry studio recording for a product film.'),
}

def modelo(tipo):
    from qwen_tts import Qwen3TTSModel
    return Qwen3TTSModel.from_pretrained(f'Qwen/Qwen3-TTS-12Hz-1.7B-{tipo}', dtype=torch.bfloat16, attn_implementation='sdpa')

def apara(x, sr):
    """Tira o silêncio das pontas, com uma folga curta e um fade de 10 ms."""
    q = sr // 100; e = np.array([np.sqrt((x[i:i + q] ** 2).mean()) for i in range(0, len(x) - q, q)])
    v = np.where(e > e.max() * .02)[0]; x = x[max(0, v[0] - 3) * q:(v[-1] + 9) * q].copy(); f = np.linspace(0, 1, q)
    x[:q] *= f; x[-q:] *= f[::-1]
    return x

if sys.argv[1] == 'criar':
    l = sys.argv[2]; torch.manual_seed(5)
    w, sr = modelo('VoiceDesign').generate_voice_design(text=VOZES[l][0], language=LINGUA[l], instruct=VOZES[l][1], max_new_tokens=260)
    sf.write(os.path.join(AQUI, 'voz', f'ref-{l}.wav'), w[0], sr); sys.exit()

l, tomadas = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 3
ids = sys.argv[3].split(',') if len(sys.argv) > 3 else list(R)
diz = {i: R[i].get('diz', {}).get(l, R[i][l]) for i in ids}
m = modelo('Base')
ref = m.create_voice_clone_prompt(ref_audio=os.path.join(AQUI, 'voz', f'ref-{l}.wav'), ref_text=VOZES[l][0])
from faster_whisper import WhisperModel
ouve = WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=torch.get_num_threads())
limpa = lambda s: re.sub(r'[^\w ]', '', s.lower()).replace('savanna', 'savana')
os.makedirs(os.path.join(AQUI, 'voz', l), exist_ok=True)
melhor = {}
for k in range(tomadas):
    torch.manual_seed(100 + k)
    w = []
    for n in range(0, len(ids), 10):    # de dez em dez, para caber na memória
        y, sr = m.generate_voice_clone(text=[diz[i] for i in ids[n:n + 10]], language=LINGUA[l], voice_clone_prompt=ref, max_new_tokens=110)
        w += y
    for i, x in zip(ids, w):
        arq = os.path.join(AQUI, 'voz', l, f'{i}.wav'); x = apara(x, sr); tmp = arq + '.tomada.wav'; sf.write(tmp, x, sr)
        dito = ' '.join(s.text.strip() for s in ouve.transcribe(librosa.resample(x.astype('f4'), orig_sr=sr, target_sr=16000), language=l, beam_size=5)[0])
        nota = difflib.SequenceMatcher(None, limpa(diz[i]), limpa(dito)).ratio()
        ritmo = len(diz[i]) / (len(x) / sr)          # letras por segundo: nem corrido, nem arrastado
        nota -= .02 * max(0, abs(ritmo - 14.5) - 2.5)
        if i not in melhor or nota > melhor[i][0]: melhor[i] = (nota, dito, len(x) / sr, k); os.replace(tmp, arq)
        else: os.remove(tmp)
    print('tomada', k, flush=True)
for i, (n, d, s, k) in melhor.items(): print(f'{i} {n:.2f} {s:.1f}s tomada {k}  {d}', flush=True)
