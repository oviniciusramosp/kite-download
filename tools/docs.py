# Gera a Documentação do site (docs/ em inglês e pt/docs/ em português) e os arquivos para IAs (llms.txt e llms-full.txt).
# Cada assunto é uma página: docs/<assunto>/index.html. O primeiro (Começar) fica na abertura, em docs/.
#
# Fontes:
# - tools/docs/<idioma>/*.md: as seções escritas para o site (começar, IA, atalhos, ajustes, agentes, dados).
# - Resources/Ajuda/<idioma>/*.md do kite-browser: os artigos da Central de Ajuda do app, iguais aos que o app mostra.
# - Sources/Kite/Features/Features.swift e Resources/l10n/traducoes.tsv do kite-browser: a lista de Recursos.
#
# Uso: python3 tools/docs.py [/caminho/do/kite-browser]   (ou KITE_BROWSER=...)
import os, re, sys, html, json, shutil, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seo

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.normpath(os.path.join(HERE, '..'))
APP = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.environ.get('KITE_BROWSER', os.path.join(SITE, '..', 'kite-browser')))
BASE = seo.BASE
ICD = os.path.join(HERE, 'filme/node_modules/@tabler/icons/icons/outline/')

for need in (ICD, os.path.join(APP, 'Resources/Ajuda/pt')):
    if not os.path.isdir(need):
        sys.exit(f'Falta {need}. Rode "cd tools/filme && npm install" e passe o caminho do kite-browser.')

def icon(n):
    s = open(ICD + n + '.svg').read()
    return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="' + ''.join(re.findall(r'<path d="([^"]+)"', s)) + '"/></svg>'

LANGS = ('en', 'pt')

# A ordem da barra lateral. Cada id é um arquivo de tools/docs, um artigo da Ajuda do app ou a lista de Recursos.
NAV = [
 (('Basics', 'Básico'), ['comecar', 'essencial', 'atalhos']),
 (('AI', 'IA'), ['escolher-ia', 'contas-da-ia', 'painel-de-ia', 'telegram']),
 (('Browsing', 'Navegação'), ['opcoes-do-site', 'ler-depois', 'janelas-privadas', 'cofre', 'extensoes', 'cursos']),
 (('Your Day', 'Seu Dia'), ['notas-do-meet', 'notas-presenciais', 'agenda', 'tarefas', 'lembretes', 'painel-pessoal']),
 (('Agents', 'Agentes'), ['servidor-mcp', 'ferramentas-dos-agentes', 'siri-e-atalhos', 'para-llms', 'central-de-ajuda']),
 (('Reference', 'Referência'), ['ajustes', 'recursos', 'dados']),
]

# Os artigos da Ajuda usam SF Symbols. No site, os ícones são do Tabler.
ICONS = {
 'contas-da-ia': 'users', 'painel-de-ia': 'message-chatbot', 'telegram': 'brand-telegram', 'opcoes-do-site': 'lock',
 'ler-depois': 'bookmark', 'janelas-privadas': 'eye-off', 'cofre': 'shield-lock', 'extensoes': 'puzzle',
 'cursos': 'download', 'notas-do-meet': 'microphone', 'notas-presenciais': 'notes', 'agenda': 'calendar',
 'tarefas': 'checklist', 'lembretes': 'alarm', 'painel-pessoal': 'layout-dashboard', 'servidor-mcp': 'plug-connected',
 'central-de-ajuda': 'book', 'recursos': 'toggle-right',
}

T = {
 'en': dict(lang='en', title='Savanna Browser Docs', h1='Docs', sub='Everything you need to set up your AI, use the tools and understand every setting.',
   desc='Savanna Browser documentation: set up Claude Code, Codex, Apple Intelligence or your own API keys, use the AI panel and the MCP server, and every setting explained.',
   home='Home', docs='Docs', dl='Download', zip='https://github.com/oviniciusramosp/kite-download/releases/latest/download/Savanna.dmg', root='../',
   filter='Filter', none='Nothing found', copy='Copy Markdown', copied='Copied', all='Copy All', toc='All Topics', prev='Previous', next='Next',
   theme='Light or Dark Theme', top='Back to Top', forai='Prefer to ask your AI? Copy all the docs and paste them into Claude or ChatGPT.',
   ogalt='Savanna Browser icon with the title Savanna Browser Docs', edit='These docs follow the app. The Help Center inside Savanna has the same articles, offline.'),
 'pt': dict(lang='pt-BR', title='Documentação do Savanna Browser', h1='Documentação', sub='Tudo para configurar a sua IA, usar as ferramentas e entender cada ajuste.',
   desc='Documentação do Savanna Browser: configure o Claude Code, o Codex, a Apple Intelligence ou as suas chaves de API, use o painel de IA e o servidor MCP, e cada ajuste explicado.',
   home='Início', docs='Documentação', dl='Baixar', zip='https://github.com/oviniciusramosp/kite-download/releases/latest/download/Savanna.dmg', root='../../',
   filter='Filtrar', none='Nada encontrado', copy='Copiar Markdown', copied='Copiado', all='Copiar Tudo', toc='Todos os Assuntos', prev='Anterior', next='Próximo',
   theme='Tema Claro ou Escuro', top='Voltar ao Topo', forai='Prefere perguntar à sua IA? Copie a documentação inteira e cole no Claude ou no ChatGPT.',
   ogalt='Ícone do Savanna Browser com o título Documentação do Savanna Browser', edit='Esta documentação acompanha o app. A Central de Ajuda dentro do Savanna tem os mesmos artigos, sem internet.'),
}
INICIO = NAV[0][1][0]

# O endereço em inglês de cada assunto. Em português, é o próprio id.
SLUG = {
 'comecar': 'get-started', 'essencial': 'essentials', 'atalhos': 'shortcuts', 'escolher-ia': 'choose-your-ai', 'contas-da-ia': 'ai-accounts',
 'painel-de-ia': 'ai-panel', 'telegram': 'telegram', 'opcoes-do-site': 'site-options', 'ler-depois': 'read-later',
 'janelas-privadas': 'private-windows', 'cofre': 'vault', 'extensoes': 'extensions', 'cursos': 'courses', 'notas-do-meet': 'meet-notes',
 'notas-presenciais': 'in-person-notes', 'agenda': 'calendar', 'tarefas': 'tasks', 'lembretes': 'reminders',
 'painel-pessoal': 'personal-dashboard', 'servidor-mcp': 'mcp-server', 'ferramentas-dos-agentes': 'agent-tools',
 'siri-e-atalhos': 'siri-and-shortcuts', 'para-llms': 'docs-for-ais', 'central-de-ajuda': 'help-center', 'ajustes': 'settings',
 'recursos': 'features', 'dados': 'data',
}
def pasta(k, sid):
    return '' if sid == INICIO else (SLUG.get(sid, sid) if k == 'en' else sid) + '/'

DOCS_URL = {'en': BASE + 'docs/', 'pt': BASE + 'pt/docs/'}

# ---------- Leitura ----------

def parse(src):
    meta, body = {}, src
    lines = src.split('\n')
    if lines and lines[0].strip() == '---':
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == '---')
        for l in lines[1:end]:
            if ':' in l:
                k, v = l.split(':', 1)
                meta[k.strip().lower()] = v.strip()
        body = '\n'.join(lines[end + 1:])
    return meta, body.strip() + '\n'

def tsv():
    out = {}
    for line in open(os.path.join(APP, 'Resources/l10n/traducoes.tsv'), encoding='utf-8'):
        if line.startswith('#') or '\t' not in line:
            continue
        cols = line.rstrip('\n').split('\t')
        out.setdefault(cols[0], cols[1] if len(cols) > 1 and cols[1] else cols[0])
    return out

def swift_block(src, name):
    """Os pares `case .x: return String(localized: "...")` de uma propriedade de Feature."""
    start = src.index(name)
    end = src.index('\n    }\n', start)
    pairs = {}
    for cases, text in re.findall(r'case ([^:]+): return String\(localized: "((?:[^"\\]|\\.)*)"\)', src[start:end]):
        for c in re.findall(r'\.(\w+)', cases):
            pairs.setdefault(c, text.replace('\\"', '"'))
    return pairs

def features(k, tr):
    src = open(os.path.join(APP, 'Sources/Kite/Features/Features.swift'), encoding='utf-8').read()
    title, summary, off = (swift_block(src, f'var {n}: String {{') for n in ('title', 'summary', 'whenOff'))
    articles = {}
    hstart = src.index('var helpArticle: String?')
    for cases, art in re.findall(r'case ([^:]+): return "([\w-]+)"', src[hstart:src.index('\n    }\n', hstart)]):
        for c in re.findall(r'\.(\w+)', cases):
            articles[c] = art
    rstart = src.index('var requires: Feature?')
    requires = {}
    for cases, need in re.findall(r'case ([^:]+): return \.(\w+)', src[rstart:src.index('\n    }\n', rstart)]):
        for c in re.findall(r'\.(\w+)', cases):
            requires[c] = need
    offdefault = re.search(r'var defaultOn: Bool \{ !\[([^\]]*)\]', src).group(1)
    offdefault = set(re.findall(r'\.(\w+)', offdefault))
    gsrc = src[src.index('enum FeatureGroup'):]
    gtitle = swift_block(gsrc, 'var title: String {')
    groups = re.findall(r'case \.(\w+): return \[([^\]]*)\]', gsrc[gsrc.index('var features: [Feature]'):])
    L = (lambda s: s) if k == 'pt' else (lambda s: tr.get(s, s))
    words = {
     'pt': dict(intro='Tudo o que dá para ligar e desligar em **Ajustes › Recursos**, na ordem dos grupos de lá. Desligado, o recurso não carrega nada e devolve a memória que usava. Quase todos começam ligados.',
                off='Desligado', dflt='Começa desligado', needs='Precisa de', more='Saiba mais'),
     'en': dict(intro='Everything you can turn on and off in **Settings › Features**, in the order of the groups there. When off, a feature loads nothing and gives back the memory it used. Almost all of them start on.',
                off='Off', dflt='Starts off', needs='Needs', more='Learn more'),
    }[k]
    out = [words['intro'], '']
    for g, items in groups:
        out += [f'## {L(gtitle[g])}', '']
        for f in re.findall(r'\.(\w+)', items):
            extra = []
            if f in offdefault: extra.append(words['dflt'])
            if f in requires: extra.append(f'{words["needs"]} **{L(title[requires[f]])}**')
            if f in articles: extra.append(f'[{words["more"]}](doc:{articles[f]})')
            tail = (' ' + '. '.join(extra) + '.') if extra else ''
            tail = tail.replace(').', ')')
            out.append(f'- **{L(title[f])}**: {L(summary[f])}. {words["off"]}: {L(off[f])}.{tail}')
        out.append('')
    t = {'pt': ('Recursos que Você Liga e Desliga', 'Cada recurso, o que ele faz e o que muda quando está desligado'),
         'en': ('Features You Turn On and Off', 'Each feature, what it does and what changes when it is off')}[k]
    return {'titulo': t[0], 'resumo': t[1]}, '\n'.join(out)

def load(k):
    tr = tsv()
    secs = {}
    for folder in (os.path.join(APP, 'Resources/Ajuda', k), os.path.join(HERE, 'docs', k)):
        for f in sorted(os.listdir(folder)):
            if f.endswith('.md'):
                meta, body = parse(open(os.path.join(folder, f), encoding='utf-8').read())
                secs[f[:-3]] = (meta, body)
    secs['recursos'] = features(k, tr)
    listed = [i for _, ids in NAV for i in ids]
    for missing in sorted(set(secs) - set(listed)):
        print(f'aviso: {missing} não está na NAV, entra em Navegação')
        NAV[2][1].append(missing)
    for gone in [i for i in listed if i not in secs]:
        sys.exit(f'{gone} está na NAV, mas não existe em {k}')
    return secs

# ---------- Markdown ----------

def slug(s):
    s = s.lower()
    for a, b in (('áàâã', 'a'), ('éê', 'e'), ('í', 'i'), ('óôõ', 'o'), ('ú', 'u'), ('ç', 'c')):
        for ch in a: s = s.replace(ch, b)
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')

def endereco(k, sid, de):
    """O endereço da página de um assunto, a partir da página de outro."""
    alvo = pasta(k, sid)
    return (alvo if de == INICIO else '../' + alvo) or './'

def inline(s, k='en', de=INICIO):
    codes = []
    def keep(m):
        codes.append('<code>' + html.escape(m.group(1), quote=False) + '</code>')
        return f'\x00{len(codes) - 1}\x00'
    s = re.sub(r'`([^`]+)`', keep, s)
    s = html.escape(s, quote=False)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    def link(m):
        text, url = m.group(1), m.group(2)
        d = re.match(r'^(?:doc|kite-ajuda):([\w-]+)', url)
        if d: url = endereco(k, d.group(1), de)
        elif de != INICIO and not re.match(r'^([a-z]+:|[/#])', url): url = '../' + url
        ext = url.startswith('http')
        return f'<a href="{html.escape(url)}"' + (' rel="noopener"' if ext else '') + f'>{text}</a>'
    s = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', link, s)
    return re.sub('\x00(\\d+)\x00', lambda m: codes[int(m.group(1))], s)

def md_html(k, body, sid):
    # Na abertura o h1 é o da Documentação, então os títulos do texto descem um nível. A classe diz o tamanho.
    desce = 1 if sid == INICIO else 0
    texto = lambda s: inline(s, k, sid)
    out, lines, i, heads = [], body.split('\n'), 0, []
    def cells(l):
        return [c.strip() for c in l.strip().strip('|').split('|')]
    while i < len(lines):
        l = lines[i]
        if not l.strip():
            i += 1; continue
        if l.startswith('```'):
            j = i + 1
            while not lines[j].startswith('```'): j += 1
            out.append('<pre><code>' + html.escape('\n'.join(lines[i + 1:j]), quote=False) + '</code></pre>')
            i = j + 1; continue
        m = re.match(r'(#{2,4}) (.+)', l)
        if m:
            n = len(m.group(1)); lvl = n + desce
            hid = f'{sid}-{slug(m.group(2))}'
            if n == 2: heads.append((hid, m.group(2)))
            out.append(f'<h{lvl} class="t{n}" id="{hid}">{texto(m.group(2))}</h{lvl}>')
            i += 1; continue
        if l.startswith('|') and i + 1 < len(lines) and re.match(r'^\|[\s:|-]+\|$', lines[i + 1].strip()):
            head = cells(l); rows = []
            i += 2
            while i < len(lines) and lines[i].startswith('|'):
                rows.append(cells(lines[i])); i += 1
            t = '<div class="tbl"><table><thead><tr>' + ''.join(f'<th>{texto(c)}</th>' for c in head) + '</tr></thead><tbody>'
            t += ''.join('<tr>' + ''.join(f'<td>{texto(c)}</td>' for c in r) + '</tr>' for r in rows)
            out.append(t + '</tbody></table></div>'); continue
        lm = re.match(r'(\d+\.|-) ', l)
        if lm:
            tag = 'ol' if lm.group(1)[0].isdigit() else 'ul'
            items = []
            while i < len(lines) and re.match(r'(\d+\.|-) ', lines[i]):
                item = re.sub(r'^(\d+\.|-) ', '', lines[i]); i += 1
                while i < len(lines) and lines[i].startswith('   ') and lines[i].strip():
                    item += ' ' + lines[i].strip(); i += 1
                items.append(f'<li>{texto(item)}</li>')
            out.append(f'<{tag}>' + ''.join(items) + f'</{tag}>'); continue
        para = [l]; i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r'(#{2,4} |```|\||(\d+\.|-) )', lines[i]):
            para.append(lines[i]); i += 1
        out.append('<p>' + texto(' '.join(para)) + '</p>')
    return '\n'.join(out), heads

def md_export(k, sid, meta, body):
    """O Markdown de uma seção para IAs: links absolutos, para funcionar fora do site."""
    page = DOCS_URL[k]
    def fix(m):
        text, url = m.group(1), m.group(2)
        d = re.match(r'^(?:doc|kite-ajuda):([\w-]+)', url)
        if d: url = page + d.group(1) + '.md'
        elif not re.match(r'^[a-z]+:', url):
            from urllib.parse import urljoin
            url = urljoin(page, url)
        return f'[{text}]({url})'
    body = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', fix, body)
    return f'# {meta["titulo"]}\n\n> {meta["resumo"]}\n\n{body.strip()}\n'

# ---------- Página ----------

from topo import topo
VERSION = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'index.html')).read().split('<small>Beta ')[1].split('<')[0]

# Muda junto com o estilo e o comportamento, para ninguém ficar com a versão guardada pelo navegador.
V = hashlib.md5(b''.join(open(os.path.join(SITE, f), 'rb').read() for f in ('docs.css', 'docs.js'))).hexdigest()[:8]

THEME = "(function(){var r=document.documentElement,m;try{m=localStorage.getItem('kite-theme')}catch(e){}if(m)r.dataset.theme=m;if(m?m=='dark':matchMedia('(prefers-color-scheme: dark)').matches)r.classList.add('dark-on')})()"

# Os endereços antigos (docs/#assunto e docs/#assunto-titulo) abrem na página do assunto.
def antigos(k, ids):
    ids = [(s, pasta(k, s)) for s in sorted((s for s in ids if s != INICIO), key=len, reverse=True)]
    return ("(function(){var h=location.hash.slice(1),l=" + json.dumps(ids, separators=(',', ':')) +
            ";for(var i=0;i<l.length;i++)if(h===l[i][0]||h.indexOf(l[i][0]+'-')===0){location.replace(l[i][1]+(h===l[i][0]?'':'#'+h));break}})()")

def menu(k, secs, sid):
    """A barra lateral, igual em todas as páginas, com o assunto atual aberto."""
    i, out = LANGS.index(k), []
    for gname, ids in NAV:
        links = []
        for s in ids:
            meta, md = secs[s]
            heads = md_html(k, md, s)[1]
            href = endereco(k, s, sid)
            words = ' '.join([meta['titulo'], meta.get('resumo', ''), meta.get('palavras', '')] + [h for _, h in heads]).lower()
            subs = ''.join(f'<li><a href="{"" if s == sid else href}#{hid}">{inline(h)}</a></li>' for hid, h in heads)
            on, atual = (' class="on"', ' aria-current="page"') if s == sid else ('', '')
            links.append(f'<li{on} data-words="{html.escape(words)}"><a class="nl" href="{href}"{atual}>{icone(s, meta)}<span>{html.escape(meta["titulo"])}</span></a>'
                         + (f'<div class="subw"><ul class="sub">{subs}</ul></div>' if subs else '') + '</li>')
        out.append(f'<div class="ng"><h3>{gname[i]}</h3><ul>{"".join(links)}</ul></div>')
    return ''.join(out)

def icone(sid, meta):
    return icon(ICONS.get(sid) or meta.get('icone', 'file'))

def page(k, secs, sid):
    t = T[k]; ini = sid == INICIO
    r = t['root'] + ('' if ini else '../')          # até a raiz do site
    d = '' if ini else '../'                        # até docs/
    ids = [s for _, g in NAV for s in g]
    meta, md = secs[sid]
    content, _ = md_html(k, md, sid)
    resumo = meta.get('resumo', '')
    if ini:
        title, desc = t['title'], t['desc']
    else:
        title = f'{meta["titulo"]} · {t["title"]}'
        desc = f'{resumo}. {t["title"]}.'
    path = {'en': 'docs/' + pasta('en', sid), 'pt': 'pt/docs/' + pasta('pt', sid)}
    other = d + ('../' if k == 'en' else '../../') + path['pt' if k == 'en' else 'en']
    abre = f"""<div class="hero">
<h1>{t['h1']}</h1>
<p>{t['sub']}</p>
<div class="ai"><p>{icon('sparkles')}{t['forai']}</p><button class="btn quiet" type="button" data-all="../llms-full.txt">{icon('copy')}<span>{t['all']}</span></button></div>
</div>
""" if ini else ''
    h = 'h2' if ini else 'h1'
    n = ids.index(sid)
    def vizinho(s, cls, rot, seta):
        return (f'<a class="{cls}" href="{endereco(k, s, sid)}">{icon(seta)}<span><small>{rot}</small>{html.escape(secs[s][0]["titulo"])}</span></a>')
    pager = ((vizinho(ids[n - 1], 'prev', t['prev'], 'arrow-left') if n else '')
             + (vizinho(ids[n + 1], 'next', t['next'], 'arrow-right') if n + 1 < len(ids) else ''))
    return f'''<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
{seo.head(k, path, title, desc, r, f'og-docs-{k}.png', t['ogalt'], seo.docs(k, title, desc, path[k], t['title'], [(pasta(k, s), secs[s][0]['titulo']) for s in ids if s != INICIO] if ini else None, meta['titulo']))}
<link rel="alternate" type="text/markdown" href="{d}{sid}.md">
<link rel="alternate" type="text/markdown" title="llms.txt" href="{r}llms.txt">
<script>{THEME}</script>
{f"<script>{antigos(k, ids)}</script>" if ini else ''}
<link rel="stylesheet" href="{r}topo.css">
<link rel="stylesheet" href="{r}docs.css?v={V}">
<script src="{r}topo.js" defer></script>
<script src="{r}docs.js?v={V}" defer></script>
</head>
<body id="top" data-copied="{t['copied']}" data-docs="{d or './'}">
{topo(k, r, '../' + d, other, 'docs', VERSION, icon, icon('download'))}
<div class="layout">
<aside>
<details class="toc" open>
<summary>{icon('list')}{t['toc']}{icon('chevron-down')}</summary>
<label class="filter">{icon('search')}<input type="search" placeholder="{t['filter']}" aria-label="{t['filter']}" autocomplete="off"></label>
<nav aria-label="{t['toc']}">
{menu(k, secs, sid)}
<p class="none" hidden>{t['none']}</p>
</nav>
</details>
</aside>
<main>
{abre}<article class="doc" id="{sid}" aria-labelledby="{sid}-t"><div class="dh"><span class="di">{icone(sid, meta)}</span><div><{h} class="t1" id="{sid}-t">{html.escape(meta['titulo'])}</{h}><p class="lead">{html.escape(resumo)}</p></div><button class="btn quiet copy" type="button" data-md="{d}{sid}.md">{icon('copy')}<span>{t['copy']}</span></button></div>{content}</article>
<nav class="pager">{pager}</nav>
<p class="note">{icon('info-circle')}{t['edit']}</p>
</main>
</div>
<a class="totop" href="#top" aria-label="{t['top']}">{icon('arrow-up')}</a>
</body>
</html>
'''

def llms_txt(all_secs):
    out = ['# Savanna Browser', '',
           '> Savanna Browser (formerly Kite) is a light native web browser for Mac, written in Swift with WebKit. It has separate profiles, tab groups, '
           'an AI panel that uses Claude Code, Codex, Apple Intelligence or your own API keys, an MCP server for other AI apps, Meet notes and much more.', '',
           'Requirements: a Mac with Apple silicon and macOS 14 or later. Free while in beta, no account required. '
           f'Download: https://github.com/oviniciusramosp/kite-download/releases/latest/download/Savanna.dmg. The app\'s own data folder, executable and MCP server keep the old name Kite (`~/Library/Application Support/Kite`, `kite-mcp`).', '',
           'When answering questions about Savanna, use the menu and button names exactly as these docs write them. '
           'Through the MCP server, the `kite_help` tool returns these same articles from the installed app.', '']
    for k, title in (('en', 'Docs'), ('pt', 'Documentação em português')):
        out += [f'## {title}', '']
        for (gname, ids) in NAV:
            for sid in ids:
                meta = all_secs[k][sid][0]
                out.append(f'- [{meta["titulo"]}]({DOCS_URL[k]}{sid}.md): {meta.get("resumo", "")}')
        out.append('')
    out += ['## Optional', '',
            f'- [Full docs in English]({BASE}llms-full.txt): every section above in one file',
            f'- [Documentação completa em português]({BASE}pt/llms-full.txt): todas as seções num arquivo só',
            f'- [Docs page]({BASE}docs/): the same content as web pages, one per topic (`docs/<topic>/`)', '']
    return '\n'.join(out)

def full(k, secs):
    head = {'en': '# Savanna Browser Docs\n\n> The whole Savanna Browser documentation in one file, for AIs. Section links point to the Markdown of each section.\n',
            'pt': '# Documentação do Savanna Browser\n\n> A documentação inteira do Savanna Browser num arquivo só, para IAs. Os links levam ao Markdown de cada seção.\n'}[k]
    parts = [head]
    for _, ids in NAV:
        for sid in ids:
            meta, body = secs[sid]
            # Cada seção desce um nível, para caber debaixo do título do arquivo.
            md = md_export(k, sid, meta, body)
            parts.append(re.sub(r'^(#+) ', lambda m: '#' + m.group(1) + ' ', md, flags=re.M))
    return '\n'.join(parts)

def main():
    all_secs = {k: load(k) for k in LANGS}
    for k in LANGS:
        out = os.path.join(SITE, 'docs' if k == 'en' else 'pt/docs')
        os.makedirs(out, exist_ok=True)
        for f in os.listdir(out):
            if f.endswith('.md'): os.remove(os.path.join(out, f))
        for sid, (meta, body) in all_secs[k].items():
            open(os.path.join(out, sid + '.md'), 'w', encoding='utf-8').write(md_export(k, sid, meta, body))
        paginas = {sid: page(k, all_secs[k], sid) for sid in all_secs[k]}
        for f in os.listdir(out):
            if os.path.isdir(os.path.join(out, f)) and f + '/' not in [pasta(k, s) for s in paginas]: shutil.rmtree(os.path.join(out, f))
        for sid, h in paginas.items():
            dest = os.path.join(out, pasta(k, sid))
            os.makedirs(dest, exist_ok=True)
            open(os.path.join(dest, 'index.html'), 'w', encoding='utf-8').write(h)
        open(os.path.join(SITE, 'llms-full.txt' if k == 'en' else 'pt/llms-full.txt'), 'w', encoding='utf-8').write(full(k, all_secs[k]))
    open(os.path.join(SITE, 'llms.txt'), 'w', encoding='utf-8').write(llms_txt(all_secs))
    print('ok', ', '.join(f'{k}: {len(all_secs[k])} seções' for k in LANGS))

main()
