# Gera o ícone e as imagens de compartilhamento do site a partir do ícone do app.
#
# - icon.svg: o ícone do Savanna montado com as camadas do Icon Composer (Resources/AppIcon.icon do kite-browser),
#   sem o vidro do macOS 26 (o navegador não desenha refração). Serve de favicon nos navegadores que aceitam SVG.
# - icon.png e icon-dark.png (512, do ícone que o macOS 27 desenha, em tools/icone/), icon-192.png, apple-touch-icon.png (180, com fundo),
#   favicon.png e favicon-dark.png (64, só a forma, um para cada tema) e favicon.ico (16, 32 e 48, para os navegadores antigos).
#   O macos-escuro.png sai do Icon Composer: ictool AppIcon.icon --export-image --platform macOS --rendition Dark (1024),
#   reduzido para 824 e posto em (100, 100) sobre o anterior, que tem a sombra do macOS. Assim fica igual ao do IconServices.
# - og-en.png, og-pt.png, og-docs-en.png e og-docs-pt.png: 1200 x 630, para links no X, iMessage, Slack, WhatsApp e afins.
#
# Uso: python3 tools/marca.py [/caminho/do/kite-browser]   (precisa do Playwright com o Chromium e do Pillow)
import os, re, sys, json, base64, subprocess, tempfile
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.normpath(os.path.join(HERE, '..'))
APP = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.environ.get('KITE_BROWSER', os.path.join(SITE, '..', 'kite-browser')))
ASSETS = os.path.join(APP, 'Resources/AppIcon.icon/Assets')
if not os.path.isdir(ASSETS):
    sys.exit(f'Falta {ASSETS}. Passe o caminho do kite-browser.')

def camada(nome, cor=None):
    s = open(os.path.join(ASSETS, nome + '.svg')).read()
    s = re.sub(r'^.*?<svg[^>]*>|</svg>\s*$', '', s, flags=re.S)
    return re.sub(r'fill="#[0-9A-Fa-f]{6}"', f'fill="{cor}"', s) if cor else s

def icone(fundo=True):
    """As camadas visíveis do icon.json, de baixo para cima, na grade de 1024 do macOS (forma de 824 com raio 185)."""
    base = '<rect x="100" y="100" width="824" height="824" rx="185" fill="url(#bg)"/>' if fundo else ''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#ececec"/></linearGradient>
<linearGradient id="sol" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f8dca3"/><stop offset="1" stop-color="#e0a55a"/></linearGradient>
<filter id="sh" filterUnits="userSpaceOnUse" x="-100" y="-100" width="712" height="712"><feDropShadow dx="0" dy="6" stdDeviation="8" flood-opacity=".22"/></filter>
</defs>
{base}
<g transform="translate(100 100) scale(1.609375)">
<g filter="url(#sh)">{camada('back3', 'url(#sol)')}</g>
<g>{camada('mid2', '#fff4d1')}</g>
<g filter="url(#sh)">{camada('pin2')}</g>
<g transform="translate(256 256) scale(1.6) translate(-256 -256)" filter="url(#sh)">{camada('pin-dot', '#ebebeb')}</g>
</g>
</svg>'''

svg = icone()
open(os.path.join(SITE, 'icon.svg'), 'w').write(re.sub(r'\n+', '\n', svg))

def data_uri(caminho, tipo):
    return f'data:{tipo};base64,' + base64.b64encode(open(caminho, 'rb').read()).decode()

# O ícone de verdade é o que o macOS 27 desenha (tools/icone/, exportado do app instalado pelo IconServices).
# Sem ele, fica o ícone montado das camadas, sem o vidro.
MACOS = {k: os.path.join(HERE, 'icone', f'macos-{k}.png') for k in ('claro', 'escuro')}
REAL = os.path.exists(MACOS['claro'])
ICON = data_uri(MACOS['claro'], 'image/png') if REAL else 'data:image/svg+xml;base64,' + base64.b64encode(svg.encode()).decode()
JANELA = data_uri(os.path.join(SITE, 'telas/01-janela.webp'), 'image/webp')

ESTILO = '''*{margin:0;box-sizing:border-box}
html,body{width:1200px;height:630px;overflow:hidden}
body{background:radial-gradient(120% 90% at 85% 110%,#fbe3b4 0,#f5f5f7 55%);font-family:"Inter Display",Inter,system-ui,sans-serif;color:#1d1d1f;position:relative}
.marca{position:absolute;left:72px;top:64px;display:flex;align-items:center;gap:16px;font:700 34px/1 "Inter Display",Inter,sans-serif;letter-spacing:-.5px}
.marca img{width:84px;height:84px;margin:-10px}
h1{position:absolute;left:72px;font-weight:700;letter-spacing:-.035em;line-height:1.02}
p{position:absolute;left:72px;font:500 26px/1.35 Inter,sans-serif;color:#6e6e73}
.janela{position:absolute;filter:drop-shadow(0 30px 50px rgb(0 0 0/.25))}
.selo{display:inline-block;font:600 18px/1 Inter,sans-serif;color:#6e6e73;padding:8px 12px;border-radius:10px;box-shadow:inset 0 0 0 1.5px #d2d2d7;margin-left:6px}'''

def pagina_site(titulo, sub, selo):
    return f'''<style>{ESTILO}
.col{{position:absolute;left:72px;top:190px;width:530px}}
h1,p{{position:static}}
h1{{font-size:68px;margin-bottom:24px}}
.janela{{left:660px;top:120px;width:760px}}</style>
<div class="marca"><img src="{ICON}">Savanna Browser<span class="selo">{selo}</span></div>
<div class="col"><h1>{titulo}</h1><p>{sub}</p></div>
<img class="janela" src="{JANELA}">'''

def pagina_docs(titulo, sub, itens):
    li = ''.join(f'<li>{x}</li>' for x in itens)
    return f'''<style>{ESTILO}
h1{{top:200px;width:1000px;font-size:96px}}
p{{top:330px;width:900px}}
ul{{position:absolute;left:72px;bottom:72px;display:flex;flex-wrap:wrap;gap:12px;width:1060px;list-style:none;padding:0}}
li{{font:600 22px/1 Inter,sans-serif;padding:14px 20px;border-radius:16px;background:rgb(0 0 0/.05)}}</style>
<div class="marca"><img src="{ICON}">Savanna Browser</div>
<h1>{titulo}</h1><p>{sub}</p><ul>{li}</ul>'''

PAGINAS = {
 'og-en.png': pagina_site('The Mac Browser for People Who Live With AI', 'Built on Safari’s engine, with your Chrome extensions and your AI.', 'Free Beta'),
 'og-pt.png': pagina_site('O Navegador de Mac para Quem Vive com IA', 'Feito sobre o motor do Safari, com as suas extensões do Chrome e a sua IA.', 'Beta Grátis'),
 'og-docs-en.png': pagina_docs('Docs', 'Set up your AI, use the tools and understand every setting.',
                               ['Claude Code', 'Codex', 'Apple Intelligence', 'MCP Server', 'Profiles', 'Shortcuts']),
 'og-docs-pt.png': pagina_docs('Documentação', 'Configure a sua IA, use as ferramentas e entenda cada ajuste.',
                               ['Claude Code', 'Codex', 'Apple Intelligence', 'Servidor MCP', 'Perfis', 'Atalhos']),
}

tmp = tempfile.mkdtemp()
trabalhos = []
for nome, corpo in PAGINAS.items():
    caminho = os.path.join(tmp, nome + '.html')
    open(caminho, 'w').write('<!DOCTYPE html><meta charset="utf-8">' + corpo)
    trabalhos.append(dict(html=caminho, png=os.path.join(SITE, nome), w=1200, h=630, transparent=False))
ic = os.path.join(tmp, 'icon.html')
open(ic, 'w').write('<!DOCTYPE html><style>html,body{margin:0;background:transparent}svg{display:block;width:1024px;height:1024px}</style>' + svg)
trabalhos.append(dict(html=ic, png=os.path.join(tmp, 'icon-1024.png'), w=1024, h=1024, transparent=True))
icf = os.path.join(tmp, 'icon-cheio.html')
# Para o apple-touch-icon: o iOS arredonda sozinho, então vai sem a margem e com fundo.
cheio = svg.replace('viewBox="0 0 1024 1024"', 'viewBox="100 100 824 824"').replace('rx="185"', 'rx="0"')
open(icf, 'w').write('<!DOCTYPE html><style>html,body{margin:0}svg{display:block;width:1024px;height:1024px}</style>' + cheio)
trabalhos.append(dict(html=icf, png=os.path.join(tmp, 'icon-cheio.png'), w=1024, h=1024, transparent=False))

js = '''const {chromium} = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const t of JSON.parse(process.argv[1])) {
    const p = await b.newPage({viewport: {width: t.w, height: t.h}});
    await p.goto('file://' + t.html); await p.waitForLoadState('load');
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({path: t.png, omitBackground: t.transparent}); await p.close();
  }
  await b.close();
})();'''
subprocess.run(['node', '-e', js, json.dumps(trabalhos)], check=True, cwd=tmp)

big = Image.open(MACOS['claro'] if REAL else os.path.join(tmp, 'icon-1024.png')).convert('RGBA').resize((1024, 1024), Image.LANCZOS)
if REAL and os.path.exists(MACOS['escuro']):
    Image.open(MACOS['escuro']).convert('RGBA').resize((512, 512), Image.LANCZOS).save(os.path.join(SITE, 'icon-dark.png'), optimize=True)
big.resize((512, 512), Image.LANCZOS).save(os.path.join(SITE, 'icon.png'), optimize=True)
big.resize((192, 192), Image.LANCZOS).save(os.path.join(SITE, 'icon-192.png'), optimize=True)
# O favicon usa só a forma, sem a margem da grade do macOS, para não ficar pequeno na aba.
fav = big.crop(big.getbbox() if REAL else (100, 100, 924, 924))
fav.save(os.path.join(SITE, 'favicon.ico'), sizes=[(16, 16), (32, 32), (48, 48)])
fav.resize((64, 64), Image.LANCZOS).save(os.path.join(SITE, 'favicon.png'), optimize=True)
if REAL and os.path.exists(MACOS['escuro']):
    # No tema escuro do navegador, a aba mostra o ícone escuro.
    esc = Image.open(MACOS['escuro']).convert('RGBA').resize((1024, 1024), Image.LANCZOS)
    esc.crop(esc.getbbox()).resize((64, 64), Image.LANCZOS).save(os.path.join(SITE, 'favicon-dark.png'), optimize=True)
if REAL:
    # O iOS arredonda sozinho: a forma do macOS, sem a margem, sobre o branco do próprio ícone.
    forma = big.crop(big.getbbox()); fundo = Image.new('RGBA', forma.size, (255, 255, 255, 255)); fundo.alpha_composite(forma)
    fundo.convert('RGB').resize((180, 180), Image.LANCZOS).save(os.path.join(SITE, 'apple-touch-icon.png'), optimize=True)
else:
    Image.open(os.path.join(tmp, 'icon-cheio.png')).convert('RGB').resize((180, 180), Image.LANCZOS).save(os.path.join(SITE, 'apple-touch-icon.png'), optimize=True)
for nome in PAGINAS:
    Image.open(os.path.join(SITE, nome)).convert('RGB').save(os.path.join(SITE, nome), optimize=True)
print('ok', ', '.join(list(PAGINAS) + ['icon.svg', 'icon.png', 'icon-192.png', 'apple-touch-icon.png', 'favicon.ico', 'favicon.png', 'favicon-dark.png']))
