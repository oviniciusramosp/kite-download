# A narração do filme, com a voz do HeyGen (só áudio, sem avatar nem vídeo).
# A chave fica como segredo de rede do ambiente, no host api.heygen.com e no cabeçalho X-Api-Key. Fora dele, ponha em HEYGEN_API_KEY.
# As falas prontas ficam em voz/<idioma>, então só precisa rodar isto quem mudar o texto.
#
# Uso: python3 voz.py vozes <idioma>              lista as vozes públicas que falam o idioma
#      python3 voz.py <en|pt> [fala,fala...]      grava as falas do roteiro.json
import base64, io, json, os, re, sys, urllib.request, wave
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__)); API = 'https://api.heygen.com/v3/models/audio/'
R = json.load(open(os.path.join(AQUI, 'roteiro.json')))

def pede(caminho, corpo=None):
    q = urllib.request.Request(API + caminho, json.dumps(corpo).encode() if corpo else None,
                               {'X-Api-Key': os.environ.get('HEYGEN_API_KEY', 'segredo-do-ambiente'), 'Content-Type': 'application/json'})
    return urllib.request.urlopen(q, timeout=180)

def fala(texto, idioma, voz):
    """O áudio vem em partes, cada uma um WAV inteiro (tts/stream), sem depender do endereço de download."""
    partes, taxa = [], 0
    for linha in pede('tts/stream', {'model': 'heygen-voice-1', 'voice_id': voz, 'text': texto, 'language': idioma}):
        linha = linha.decode().strip()
        if not linha.startswith('data:') or linha.endswith('[DONE]'): continue
        e = json.loads(linha[5:])
        if e['type'] == 'error': raise RuntimeError(e['detail'])
        if e['type'] == 'audio':
            w = wave.open(io.BytesIO(base64.b64decode(e['audio']))); taxa = w.getframerate(); partes.append(np.frombuffer(w.readframes(w.getnframes()), '<i2'))
    return np.concatenate(partes).astype(float) / 32768, taxa

def apara(x, sr):
    """Tira o silêncio das pontas, com uma folga curta e um fade de 10 ms."""
    q = sr // 100; e = np.array([np.sqrt((x[i:i + q] ** 2).mean()) for i in range(0, len(x) - q, q)])
    v = np.where(e > e.max() * .02)[0]; x = x[max(0, v[0] - 3) * q:(v[-1] + 9) * q].copy(); f = np.linspace(0, 1, q)
    x[:q] *= f; x[-q:] *= f[::-1]
    return x

if __name__ == '__main__':
    if sys.argv[1] == 'vozes':
        print(json.dumps(json.load(pede('voices?type=public')), ensure_ascii=False, indent=1)); sys.exit()
    l = sys.argv[1]; ids = sys.argv[2].split(',') if len(sys.argv) > 2 else list(R['falas'])
    os.makedirs(os.path.join(AQUI, 'voz', l), exist_ok=True)
    for i in ids:
        f = R['falas'][i]; x, sr = fala(f.get('diz', {}).get(l, f[l]), l, R['vozes'][l]); x = apara(x, sr)
        with wave.open(os.path.join(AQUI, 'voz', l, i + '.wav'), 'wb') as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(x, -1, 1) * 32767).astype('<i2').tobytes())
        print(i, f'{len(x) / sr:.1f}s', f[l], flush=True)
