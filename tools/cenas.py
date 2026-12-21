# Cenas animadas dos argumentos: uma janela do Savanna desenhada em HTML (barra lateral, barra do topo e página),
# com o cursor e a função acontecendo, no lugar de um print parado. O roteiro de cada cena fica no cenas.js,
# e o desenho no cenas.css. Tudo é desenhado em 720 x 450 e o cenas.js escala para o tamanho do bloco.
# Os ícones são do Tabler (MIT), como no resto do site.
import html

E = html.escape

def textos(k):
    pt = k == 'pt'
    return dict(
        pinned='Fixadas' if pt else 'Pinned', groups='Grupos' if pt else 'Groups', newtab='Nova Aba' if pt else 'New Tab',
        personal='Pessoal' if pt else 'Personal', work='Trabalho' if pt else 'Work', private='Janela Privada' if pt else 'Private Window',
        ask='Resuma esta página' if pt else 'Summarize this page', ai_h='Resumo da Página' if pt else 'Page Summary',
        ai_lines=(['Novidades de fim de ano na página inicial', 'iPhone, AirPods e Apple Watch em destaque', 'Entrega até o Natal para pedidos de hoje', 'Troca de aparelho com desconto']
                  if pt else ['Holiday picks lead the home page', 'iPhone, AirPods and Apple Watch up front', 'Delivery by Christmas on orders today', 'Trade in your device for credit']),
        mem='Memória' if pt else 'Memory', mem_free='livre para a sua IA' if pt else 'free for your AI', frozen='congelada' if pt else 'frozen',
        notes='Notas' if pt else 'Notes', feed='Falas' if pt else 'Feed', minutes='Ata' if pt else 'Minutes', shot='Print da tela' if pt else 'Screenshot',
        rec='Capturando legendas' if pt else 'Capturing captions',
        tasks='3 tarefas para a equipe' if pt else '3 tasks for the team',
        lines=([('AS', 'Ana', 'Bom dia! Vamos ver o lançamento.'), ('BB', 'Bruno', 'O login novo já está no ar.'), ('CM', 'Carla', 'Reviso tudo hoje à tarde.')]
               if pt else [('AS', 'Ana', 'Morning! Let’s go over the launch.'), ('BB', 'Bruno', 'The new sign in is live.'), ('CM', 'Carla', 'I’ll review it this afternoon.')]),
        msg='Plano do trimestre, pode revisar?' if pt else 'Q3 plan, can you take a look?', doc='Plano do Trimestre' if pt else 'Q3 Plan',
        opened='Aberto no perfil Trabalho' if pt else 'Opened in Work',
        later='Ler Depois' if pt else 'Read Later', bookmarks='Favoritos' if pt else 'Bookmarks',
        locked='Janelas Privadas Trancadas' if pt else 'Private Windows Locked', unlock='Destrancar' if pt else 'Unlock',
        blocked='bloqueados' if pt else 'blocked', ad='Anúncio' if pt else 'Ad',
    )

def janela(icon, perfil, cor, abas, pagina, endereco, painel='', classe='', extra=''):
    """Uma janela do Savanna: perfil, abas (nome, cor do ícone, ativa), barra do topo e página."""
    linhas = ''.join(
        f'<li class="tab{" on" if on else ""}"{f' data-tab="{E(d)}"' if d else ""}><i class="fav" style="--f:{c}"></i><span>{E(n)}</span></li>'
        for n, c, on, d in abas)
    return f'''<div class="w {classe}" style="--pc:{cor}">
<aside class="w-side"><div class="w-dots"><i></i><i></i><i></i></div>
<div class="w-prof"><b class="pdot"></b><span class="pname">{E(perfil)}</span></div>
<ul class="w-tabs">{linhas}</ul>
<div class="w-new">{icon("plus")}<span></span></div></aside>
<div class="w-main"><div class="w-bar"><span class="w-ic">{icon("layout-sidebar")}</span><span class="w-ic">{icon("chevron-left")}</span><span class="w-ic">{icon("chevron-right")}</span><span class="w-ic">{icon("refresh")}</span>
<div class="w-addr">{icon("lock")}<span>{E(endereco)}</span></div>{extra}<span class="w-ic w-ai">{icon("sparkles")}</span></div>
<div class="w-page">{pagina}</div></div>
{painel}
</div>'''

def pagina_loja():
    return '<div class="pg-hero"><i class="pg-art"></i><b></b><b class="s"></b><i class="pg-btn"></i></div><div class="pg-row"><i></i><i></i><i></i></div>'

CUR = '<svg class="cur" viewBox="0 0 24 32" aria-hidden="true"><path d="M3.5 2.5v22.2l5.3-5.1 3.6 8.4 3.9-1.7-3.6-8.2h7.4z"/></svg>'

def cena(nome, k, icon):
    t = textos(k)
    tabs = [('Mail', '#ea4335', False, ''), ('Calendar', '#4285f4', False, ''), ('apple.com', '#1d1d1f', True, ''), ('The Verge', '#5200ff', False, ''), ('YouTube', '#ff0033', False, '')]
    if nome == 'ai':
        lis = ''.join(f'<li><i></i>{E(x)}</li>' for x in t['ai_lines'])
        painel = f'''<div class="w-panel"><div class="pn-head">{icon("sparkles")}<b>Claude</b></div>
<div class="pn-body"><p class="chip">{E(t["ask"])}</p><p class="ubub">{E(t["ask"])}</p><div class="think"><i></i><i></i><i></i></div>
<div class="answer"><h4>{E(t["ai_h"])}</h4><ul>{lis}</ul></div></div><div class="pn-input"></div></div>'''
        corpo = janela(icon, t['personal'], '#34c759', tabs, pagina_loja(), 'apple.com', painel)
    elif nome == 'memory':
        abas = [('Mail', '#ea4335', False, 'z'), ('Figma', '#a259ff', False, 'z'), ('apple.com', '#1d1d1f', True, ''), ('The Verge', '#5200ff', False, 'z'),
                ('YouTube', '#ff0033', False, 'z'), ('Docs', '#4285f4', False, 'z'), ('Notion', '#1d1d1f', False, 'z')]
        painel = f'''<div class="w-panel mem"><div class="pn-head">{icon("cpu")}<b>{E(t["mem"])}</b></div>
<div class="mem-n"><b class="gb">3.4</b> GB</div><div class="mem-bar"><i></i></div>
<p class="mem-free">{icon("sparkles")}<span><b class="fr">0.0</b> GB {E(t["mem_free"])}</span></p></div>'''
        corpo = janela(icon, t['personal'], '#34c759', abas, pagina_loja(), 'apple.com', painel, 'panel-on')
    elif nome == 'meet':
        gente = ''.join(f'<div class="p" data-p="{n}"><b style="--a:{c}">{a}</b><span>{E(nm)}</span></div>'
                        for n, (a, nm, _), c in zip(range(3), t['lines'], ['#1e8e3e', '#1a73e8', '#a142f4'])) + '<div class="p"><b style="--a:#e37400">V</b><span>Vini</span></div>'
        falas = ''.join(f'<li class="fala" data-n="{n}"><b style="--a:{c}">{a}</b><div><span>{E(nm)}</span><p>{E(x)}</p></div></li>'
                        for n, ((a, nm, x), c) in enumerate(zip(t['lines'], ['#1e8e3e', '#1a73e8', '#a142f4'])))
        foto = f'<li class="fala foto"><i class="thumb"></i><div><span>{E(t["shot"])}</span><p>10:02</p></div></li>'
        falas = falas.replace('<li class="fala" data-n="2">', foto + '<li class="fala" data-n="2">')
        painel = f'''<div class="w-panel meet"><div class="pn-head">{icon("notes")}<b>{E(t["notes"])}</b><span class="rec"><i></i>{E(t["rec"])}</span></div>
<div class="seg"><span class="on">{E(t["feed"])}</span><span>{E(t["minutes"])}</span></div>
<ul class="feed">{falas}</ul>
<div class="ata"><h4>{E(t["minutes"])}</h4><i></i><i></i><i class="s"></i><p>{icon("check")}{E(t["tasks"])}</p></div></div>'''
        ctl = ''.join(f'<span class="cb{c}">{icon(n)}</span>' for n, c in [('microphone', ''), ('video', ''), ('badge-cc', ' cc'), ('hand-stop', ''), ('phone-off', ' hang')])
        pagina = (f'<div class="call">{gente}<div class="cap"><b class="av"></b><div><span class="nm"></span><p class="tx"></p></div></div>'
                  f'<div class="ctl">{ctl}</div><i class="flash"></i></div>')
        abas = [('Mail', '#ea4335', False, ''), ('Meet', '#00897b', True, ''), ('Calendar', '#4285f4', False, ''), ('Docs', '#4285f4', False, '')]
        corpo = janela(icon, t['work'], '#0a84ff', abas, pagina, 'meet.google.com', painel, 'panel-on')
    elif nome == 'profiles':
        pagina = f'''<div class="chat"><div class="m"><b style="--a:#e37400">L</b><div><span>Lia</span><p>{E(t["msg"])}</p>
<a class="lnk">{icon("file-text")}docs.google.com/…/u/work@acme.com</a></div></div></div>
<div class="doc"><h5>{E(t["doc"])}</h5><i></i><i></i><i class="s"></i><i></i><i class="s"></i></div>'''
        abas = [('Slack', '#4a154b', True, 'slack'), ('Mail', '#ea4335', False, ''), ('YouTube', '#ff0033', False, ''), ('Spotify', '#1db954', False, '')]
        corpo = janela(icon, t['personal'], '#34c759', abas, pagina, 'app.slack.com', '', 'prof')
        corpo = corpo.replace('<span class="pname">', f'<span class="pname" data-alt="{E(t["work"])}">')
        corpo = corpo.replace('<ul class="w-tabs">', f'<ul class="w-tabs"><li class="tab newdoc"><i class="fav" style="--f:#4285f4"></i><span>{E(t["doc"])}</span></li>')
        corpo += f'<p class="toast">{icon("user-circle")}{E(t["opened"])}</p>'
    elif nome == 'later':
        abas = [('Mail', '#ea4335', False, ''), ('Calendar', '#4285f4', False, ''), ('Long read · The Verge', '#5200ff', True, 'go'), ('YouTube', '#ff0033', False, '')]
        fav = ''.join(f'<span class="bm"><i class="fav" style="--f:{c}"></i>{E(n)}</span>' for n, c in [('Gmail', '#ea4335'), ('Figma', '#a259ff'), ('GitHub', '#1d1d1f'), ('Notion', '#1d1d1f')])
        itens = [('Long read · The Verge', '#5200ff', 'novo'), ('How WebKit renders', '#0071e3', ''), ('Recipe: pão de queijo', '#e37400', 'feito')]
        lista = ''.join(f'<li class="rl {c}"><i class="ck">{icon("check")}</i><i class="fav" style="--f:{f}"></i><span>{E(n)}</span></li>' for n, f, c in itens)
        painel = f'<div class="w-panel later"><div class="pn-head">{icon("bookmark")}<b>{E(t["later"])}</b></div><ul class="rls">{lista}</ul></div>'
        pagina = '<div class="article"><h5></h5><i></i><i></i><i class="s"></i><i></i><i></i><i class="s"></i></div>'
        corpo = janela(icon, t['personal'], '#34c759', abas, pagina, 'theverge.com', painel, 'lat panel-on')
        corpo = corpo.replace('<div class="w-page">', f'<div class="w-bms">{icon("star")}{fav}</div><div class="w-page">')
        corpo += '<p class="keys"><kbd>⇧</kbd><kbd>⌘</kbd><kbd>L</kbd></p>'
    elif nome == 'lock':
        abas = [('Bank', '#0a84ff', False, ''), ('Health Portal', '#34c759', True, ''), ('Gift Ideas', '#e37400', False, '')]
        capa = f'<div class="cover"><span class="lk">{icon("lock")}</span><b>{E(t["locked"])}</b><button>{icon("fingerprint")}{E(t["unlock"])}</button></div>'
        corpo = janela(icon, t['private'], '#7d5fff', abas, pagina_loja(), 'portal.health', '', 'priv') + capa
    elif nome == 'ads':
        pagina = f'''<div class="news"><h5></h5><i></i><i class="s"></i>
<div class="ad" data-n="0"><span>{E(t["ad"])}</span></div><i></i><i></i><div class="ad" data-n="1"><span>{E(t["ad"])}</span></div><i class="s"></i>
<div class="ad side" data-n="2"><span>{E(t["ad"])}</span></div></div>'''
        extra = f'<span class="w-ic shield">{icon("shield-check")}<b class="cnt">0</b></span>'
        corpo = janela(icon, t['personal'], '#34c759', tabs, pagina, 'news.example', '', 'adsw', extra)
    else:
        return ''
    return f'<figure class="sv" data-scene="{nome}" aria-hidden="true"><div class="sv-in">{corpo}{CUR}</div></figure>'

# Qual cena entra no lugar de cada print.
POR_PRINT = {'03-ia': 'ai', '10-memoria': 'memory', '11-notas-meet': 'meet', '02b-perfis': 'profiles',
             '04-grupos': 'later', '09b-privada-trancada': 'lock', '07-bloqueio': 'ads'}
