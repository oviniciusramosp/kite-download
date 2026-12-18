# Monta as imagens do tour: cada print real do Kite dentro do MacBook Pro da Apple (Product Bezels).
# A moldura da Apple só sai junto com um print, nunca sozinha (é o que a licença dela permite).
# Uso: python3 tools/telas.py /pasta/com/os/prints   (a pasta tem macbook-pro.png e os PNGs do Kite)
import os, sys
from PIL import Image, ImageFilter

RAW = sys.argv[1]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'telas')
W = 2840                                  # largura final (2/3 do original da Apple)
SCREEN = (394, 367, 3866, 2553)           # área transparente da tela no macbook-pro.png (4260 x 2840)

frame = Image.open(os.path.join(RAW, 'macbook-pro.png')).convert('RGBA')
raw = lambda n: Image.open(os.path.join(RAW, n + '.png')).convert('RGBA')

def floating(base, win):
    """Uma janela menor (Ajustes) por cima da janela principal, com sombra, como no macOS."""
    base = base.copy()
    x, y = (base.width - win.width) // 2, (base.height - win.height) // 2 + 40
    a = win.split()[3]
    shadow = Image.new('RGBA', base.size, (0, 0, 0, 0))
    s = Image.new('RGBA', win.size, (0, 0, 0, 110)); s.putalpha(a.point(lambda v: v * 110 // 255))
    shadow.paste(s, (x, y + 30), s)
    shadow = shadow.filter(ImageFilter.GaussianBlur(60))
    base.alpha_composite(shadow)
    base.alpha_composite(win, (x, y))
    return base

def tela(name, shot):
    l, t, r, b = SCREEN
    sw, sh = r - l, b - t
    k = max(sw / shot.width, sh / shot.height)
    s = shot.resize((round(shot.width * k), round(shot.height * k)), Image.LANCZOS)
    s = s.crop(((s.width - sw) // 2, (s.height - sh) // 2, (s.width - sw) // 2 + sw, (s.height - sh) // 2 + sh))
    screen = Image.new('RGBA', (sw, sh), (0, 0, 0, 255)); screen.alpha_composite(s)
    out = Image.new('RGBA', frame.size, (0, 0, 0, 0))
    out.paste(screen, (l, t))
    out.alpha_composite(frame)
    out = out.resize((W, round(frame.height * W / frame.width)), Image.LANCZOS)
    out.save(os.path.join(OUT, name + '.webp'), 'WEBP', quality=82, method=6)
    print(name, os.path.getsize(os.path.join(OUT, name + '.webp')) // 1024, 'KB')

os.makedirs(OUT, exist_ok=True)
for n in ['01-janela', '02-perfis', '02b-perfis', '03-ia', '04-grupos', '05-opcoes-do-site', '06-escuro',
          '08-player-pilula', '08b-player-aberto', '09-privada', '09b-privada-trancada', '11-notas-meet']:
    tela(n, raw(n))
tela('07-bloqueio', floating(raw('01-janela'), raw('07-bloqueio')))
tela('10-memoria', floating(raw('01-janela'), raw('10-memoria')))
