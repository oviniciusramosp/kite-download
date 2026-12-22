# As janelas do Savanna que aparecem no filme: as mesmas cenas do site (tools/cenas.py), sem o recorte.
# Uso: python3 janelas.py <en|pt>   (escreve o JSON na saída)
import json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..'))
import cenas
k = sys.argv[1]
out = {}
for nome in ('ai', 'memory', 'meet', 'profiles', 'ads', 'lock'):
    h = cenas.cena(nome, k, '../../')
    out[nome] = re.search(r'<div class="camv"[^>]*>(.*)</div><svg class="cur"', h, re.S).group(1)
app = os.path.join(AQUI, '..', '..', '..', 'kite-browser', 'Resources', 'AppIcon.icon', 'Assets')
def camada(n):
    s = open(os.path.join(app, n + '.svg')).read()
    return re.sub(r'^.*?<svg[^>]*>|</svg>\s*$', '', s, flags=re.S)
json.dump({'win': out, 'cur': cenas.CUR, 't': cenas.textos(k), 'claude': cenas.claude_logo(), 'pasta': cenas.pasta(True),
           'sf': {n: cenas.sf(n, 14) for n in ('sparkle', 'plus', 'lock.fill', 'arrow.up')},
           'icone': {n: camada(n) for n in ('back3', 'mid2', 'pin2', 'pin-dot')}}, sys.stdout, ensure_ascii=False)
