# A narração em português, com o Kokoro-82M (Apache 2.0), rodando na máquina, sem conta nem chave.
# O português sai de fonemas do Brasil (espeak pt-br) e da voz brasileira pf_dora. O Qwen3-TTS, que faz o inglês
# (voz.py), puxa para o sotaque de Portugal, por isso cada idioma tem o seu.
#
# Preparo: python3 -m venv k && k/bin/pip install kokoro-onnx soundfile
#          de huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX, baixe onnx/model.onnx e voices/pf_dora.bin
# Uso:     k/bin/python voz-pt.py <pasta do modelo> [fala,fala...]
import json, os, sys
import numpy as np, onnxruntime as ort, soundfile as sf
from kokoro_onnx.tokenizer import Tokenizer

AQUI = os.path.dirname(os.path.abspath(__file__)); SR = 24000
R = json.load(open(os.path.join(AQUI, 'roteiro.json')))['falas']
# Palavras em inglês, escritas como se fala no Brasil. Sem isso, o espeak lê letra por letra ou inventa.
INGLES = {'Chrome': 'Crômi', 'Claude': 'Clód', 'Codex': 'Códecs', 'Touch ID': 'Tâtch Ai Di', 'login': 'loguím', 'apps': 'épis', 'Safari': 'Safári'}

pasta = sys.argv[1]; ids = sys.argv[2].split(',') if len(sys.argv) > 2 else list(R)
fala = ort.InferenceSession(os.path.join(pasta, 'onnx/model.onnx')); tk = Tokenizer()
voz = np.fromfile(os.path.join(pasta, 'voices/pf_dora.bin'), '<f4').reshape(-1, 1, 256)

def fonemas(texto):
    for de, para in INGLES.items(): texto = texto.replace(de, para)
    return tk.phonemize(texto, 'pt-br').replace('ɾə', 'ɾ').replace('ˌiˈa', 'ˈiˈa')    # o espeak põe um "a" no meio de "perfil" e engole o i de "IA"

def apara(x):
    """Tira o silêncio das pontas, com uma folga curta e um fade de 10 ms."""
    q = SR // 100; e = np.array([np.sqrt((x[i:i + q] ** 2).mean()) for i in range(0, len(x) - q, q)])
    v = np.where(e > e.max() * .02)[0]; x = x[max(0, v[0] - 3) * q:(v[-1] + 9) * q].copy(); f = np.linspace(0, 1, q)
    x[:q] *= f; x[-q:] *= f[::-1]
    return x

os.makedirs(os.path.join(AQUI, 'voz/pt'), exist_ok=True)
for i in ids:
    p = fonemas(R[i].get('diz', {}).get('pt', R[i]['pt'])); t = tk.tokenize(p)
    x = fala.run(None, {'input_ids': np.array([[0, *t, 0]], np.int64), 'style': voz[len(t)], 'speed': np.array([1.0], np.float32)})[0].squeeze()
    x = apara(x); sf.write(os.path.join(AQUI, 'voz/pt', f'{i}.wav'), x, SR); print(f'{i} {len(x) / SR:.1f}s  {p}', flush=True)
