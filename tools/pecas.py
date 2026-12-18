# Recorta dos prints reais do Kite os pedaços de interface que os cartões numerados animam (pecas/*.webp).
# Uso: python3 tools/pecas.py /pasta/com/os/prints
import os, sys, json
import numpy as np
from PIL import Image, ImageDraw

RAW = sys.argv[1]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pecas')
os.makedirs(OUT, exist_ok=True)
shot = lambda n: Image.open(os.path.join(RAW, n + '.png')).convert('RGBA')
sizes = {}
pos = {}

def save(name, im, radius=0):
    if radius:
        m = Image.new('L', im.size, 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), radius, fill=255)
        im.putalpha(m)
    im.save(os.path.join(OUT, name + '.webp'), 'WEBP', quality=88, method=6)
    sizes[name] = [im.width // 2, im.height // 2]

def lines(im, box, bg=240, join=12):
    """Faixas de texto de uma área: linhas que não são só fundo, juntando as muito próximas."""
    a = np.array(im.convert('L').crop(box)).astype(int)
    blank = (a >= bg).all(axis=1)
    runs, s = [], None
    for y, b in enumerate(blank):
        if not b and s is None: s = y
        if b and s is not None: runs.append([s, y]); s = None
    out = []
    for r in runs:
        if out and r[0] - out[-1][1] < join: out[-1][1] = r[1]
        else: out.append(r)
    return [(box[0], box[1] + a0 - 10, box[2], box[1] + b0 + 10) for a0, b0 in out]

# 01 Opções do site: o painel inteiro e as duas posições da chave (desligada e ligada).
o = shot('05-opcoes-do-site')
save('opcoes', o.crop((1130, 105, 1767, 1127)), 34)
save('chave-off', o.crop((1646, 362, 1738, 408)))
save('chave-on', o.crop((1646, 442, 1738, 488)))

# 02 Player: a pílula da barra do topo e o player aberto.
save('pilula', shot('08-player-pilula').crop((2166, 22, 2281, 81)))
save('player', shot('08b-player-aberto').crop((1882, 18, 2566, 386)), 56)

# 03 IA: a pergunta e cada linha da resposta, para entrar como se estivesse sendo escrita.
ia = shot('03-ia')
ai = lines(ia, (2070, 120, 2860, 1340))
for n, b in enumerate(ai):
    save(f'ia-{n:02d}', ia.crop(b)); pos[f'ia-{n:02d}'] = [(b[0] - 2052) // 2, b[1] // 2]

# 04 Notas do Meet: o cabeçalho e cada fala.
m = shot('11-notas-meet')
save('meet-topo', m.crop((2152, 0, 2880, 210)))
for n, (a, b) in enumerate([(236, 351), (372, 521), (542, 691), (712, 827)]):
    save(f'meet-{n}', m.crop((2176, a, 2806, b + 1)), 24)

# 05 Janela privada trancada: cadeado, título, subtítulo e o botão.
p = shot('09b-privada-trancada')
for name, b in [('priv-cadeado', (1376, 728, 1504, 856)), ('priv-titulo', (1250, 888, 1630, 928)),
                ('priv-sub', (1270, 933, 1610, 970)), ('priv-botao', (1335, 1000, 1545, 1072))]:
    save(name, p.crop(b))

# 06 Memória: o quadro "Kite Now" e o quadro dos recursos.
mem = shot('10-memoria')
save('mem-agora', mem.crop((474, 196, 1520, 604)), 24)
save('mem-recursos', mem.crop((474, 716, 1520, 1068)), 24)
save('mem-botao', mem.crop((1213, 512, 1500, 584)), 18)

# Fundos: o pedaço da janela real onde cada peça aparece.
save('fundo-opcoes', shot('01-janela').crop((1080, 0, 1976, 840)))
save('fundo-player', shot('08-player-pilula').crop((1700, 0, 2596, 840)))
save('fundo-ia', ia.crop((2052, 0, 2880, 120)))

json.dump({'size': sizes, 'pos': pos}, open(os.path.join(OUT, 'tamanhos.json'), 'w'), indent=0)
print(len(sizes), 'peças', sum(os.path.getsize(os.path.join(OUT, f)) for f in os.listdir(OUT)) // 1024, 'KB')
