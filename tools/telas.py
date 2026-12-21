# Grava em telas/<print>.webp cada janela real do Savanna, com os cantos transparentes.
# A página inicial mostra cada uma recortada perto da parte que importa (CROP, no site.py).
# Uso: python3 tools/telas.py /pasta/com/os/prints   (os PNGs de 2880 x 1800 do Savanna)
import os, sys, glob
from PIL import Image, ImageFilter

RAW = sys.argv[1]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'telas')
raw = lambda n: Image.open(os.path.join(RAW, n + '.png')).convert('RGBA')

def floating(base, win):
    """Uma janela menor (Ajustes) por cima da janela principal, com sombra, como no macOS."""
    base = base.copy()
    x, y = (base.width - win.width) // 2, (base.height - win.height) // 2 + 40
    shadow = Image.new('RGBA', base.size, (0, 0, 0, 0))
    s = Image.new('RGBA', win.size, (0, 0, 0, 0)); s.putalpha(win.split()[3].point(lambda v: v * 110 // 255))
    shadow.paste(s, (x, y + 30), s)
    base.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(60)))
    base.alpha_composite(win, (x, y))
    return base

os.makedirs(OUT, exist_ok=True)
for f in glob.glob(os.path.join(OUT, '*.webp')): os.remove(f)

def janela(name, im):
    im.save(os.path.join(OUT, name + '.webp'), 'WEBP', quality=86, method=6)
    print(name, os.path.getsize(os.path.join(OUT, name + '.webp')) // 1024, 'KB')

for n in ['01-janela', '02-perfis', '02b-perfis', '03-ia', '04-grupos', '05-opcoes-do-site', '06-escuro',
          '08-player-pilula', '08b-player-aberto', '09-privada', '09b-privada-trancada', '11-notas-meet']:
    janela(n, raw(n))
janela('07-bloqueio', floating(raw('01-janela'), raw('07-bloqueio')))
janela('10-memoria', floating(raw('01-janela'), raw('10-memoria')))
