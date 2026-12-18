# Monta as imagens do tour do topo.
# - telas/mesa.webp: o MacBook Pro da Apple (Product Bezels) com um papel de parede nosso e a janela do Kite na tela.
#   A licença da Apple só permite o MacBook mostrando o app, então ele nunca sai sozinho.
#   A moldura da Apple só sai junto de uma tela montada, nunca sozinha, como a licença dela pede.
# - telas/<print>.webp: cada janela real do Kite, com os cantos transparentes, que o demo.js põe no centro da tela.
# Uso: python3 tools/telas.py /pasta/com/os/prints   (a pasta tem macbook-pro.png e os PNGs de 2880 x 1800 do Kite)
import os, sys, glob
import numpy as np
from PIL import Image, ImageFilter

RAW = sys.argv[1]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'telas')
W = 2840                                  # largura da mesa (2/3 do original da Apple)
SCREEN = (394, 287, 3866, 2553)           # área transparente da tela no macbook-pro.png (4260 x 2840)
raw = lambda n: Image.open(os.path.join(RAW, n + '.png')).convert('RGBA')

def wallpaper(w, h):
    """Papel de parede original: manchas de cor desfocadas nos azuis do Kite."""
    small = Image.new('RGB', (w // 8, h // 8))
    y, x = np.mgrid[0:small.height, 0:small.width].astype(float)
    x /= small.width; y /= small.height
    base = np.array([18, 52, 120], float) * (1 - y[..., None]) + np.array([60, 130, 235], float) * y[..., None]
    for cx, cy, r, c in [(.15, .2, .45, (120, 190, 255)), (.8, .3, .5, (150, 120, 255)), (.55, .95, .55, (110, 220, 255)), (.95, .9, .35, (255, 170, 210))]:
        d = np.exp(-(((x - cx) ** 2 + (y - cy) ** 2) / (r * r)) * 3)[..., None]
        base = base * (1 - d * .65) + np.array(c, float) * d * .65
    small = Image.fromarray(base.clip(0, 255).astype('uint8')).filter(ImageFilter.GaussianBlur(6))
    return small.resize((w, h), Image.BICUBIC)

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

frame = Image.open(os.path.join(RAW, 'macbook-pro.png')).convert('RGBA')
l, t, r, b = SCREEN
mesa = Image.new('RGBA', frame.size, (0, 0, 0, 0))
mesa.paste(wallpaper(r - l, b - t), (l, t))
# A janela do Kite entra na própria mesa (mesmo lugar do .win no style.css), para o MacBook nunca existir sem o app na tela.
mw = round(frame.width * .6357); mh = round(mw / 1.6)
mesa.alpha_composite(raw('01-janela').resize((mw, mh), Image.LANCZOS), (round(frame.width * .18215), round(frame.height * .205)))
mesa.alpha_composite(frame)
mesa.resize((W, round(frame.height * W / frame.width)), Image.LANCZOS).save(os.path.join(OUT, 'mesa.webp'), 'WEBP', quality=86, method=6)

def janela(name, im):
    im.save(os.path.join(OUT, name + '.webp'), 'WEBP', quality=86, method=6)
    print(name, os.path.getsize(os.path.join(OUT, name + '.webp')) // 1024, 'KB')

for n in ['01-janela', '02-perfis', '02b-perfis', '03-ia', '04-grupos', '05-opcoes-do-site', '06-escuro',
          '08-player-pilula', '08b-player-aberto', '09-privada', '09b-privada-trancada', '11-notas-meet']:
    janela(n, raw(n))
janela('07-bloqueio', floating(raw('01-janela'), raw('07-bloqueio')))
janela('10-memoria', floating(raw('01-janela'), raw('10-memoria')))
print('mesa', os.path.getsize(os.path.join(OUT, 'mesa.webp')) // 1024, 'KB')
