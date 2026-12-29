# Cenas animadas dos argumentos: a janela do Savanna redesenhada em HTML, um para um com o app.
# As medidas são as do código (kite-browser, SwiftUI) e as dos prints reais (telas/, 1440 x 900 pontos):
# barra lateral de 264, barra do topo de 52, linhas de 36 com 4 de espaço, painéis laterais de 440.
# Os ícones são os SF Symbols que o app usa, exportados do Mac em vetor (tools/simbolos), e os favicons
# são os que o próprio Savanna guardou (cenas/fav). As páginas são recortes dos prints reais (apple.com e
# Wikipédia) ou réplicas fiéis do site (Meet, WhatsApp, Docs, notícias), com os ícones do Material Symbols.
# Cada cena é uma janela de verdade com uma câmera: o recorte que aparece no site, em pontos, escalado
# pelo cenas/motor.js. O roteiro de cada cena fica no cenas/roteiros.json (formato no topo do motor.js).
import html, json, os, re, subprocess, functools

E = html.escape
AQUI = os.path.dirname(os.path.abspath(__file__))
SIMB = os.path.join(AQUI, 'simbolos')
MAT = os.path.join(AQUI, 'material')


@functools.lru_cache(None)
def _svg(nome):
    """O SF Symbol em SVG, a partir do PDF vetorial exportado do Mac (pdftocairo)."""
    for arq in (f'{nome}-medium.pdf', f'{nome}.pdf'):
        pdf = os.path.join(SIMB, arq)
        if os.path.exists(pdf):
            out = subprocess.run(['pdftocairo', '-svg', pdf, '-'], capture_output=True, text=True).stdout
            info = subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout
            w, h = re.search(r'Page size:\s+([\d.]+) x ([\d.]+)', info).groups()
            corpo = re.sub(r'<\?xml[^>]*>|<svg[^>]*>|</svg>', '', out)
            corpo = re.sub(r'fill="rgb\([^)]*\)"', 'fill="currentColor"', corpo)
            corpo = re.sub(r'(fill|stroke)-opacity="1"', '', corpo)
            corpo = re.sub(r'\s+', ' ', corpo).strip()
            if nome == 'ellipsis':
                # As três bolinhas em caminhos separados, para a cor variável acender uma de cada vez, como no SF Symbols.
                m = re.search(r'<path([^>]*?) d="([^"]+)"', corpo)
                partes = ['M' + x for x in m.group(2).split('M') if x.strip()]
                corpo = ''.join(f'<path d="{d.strip()}"/>' for d in partes)
            return float(w), float(h), corpo, arq.endswith('-medium.pdf')
    return None


# Ainda não exportados do Mac: desenhados no traço do peso medium, na mesma caixa de 14 pontos.
_T = 'fill="none" stroke="currentColor" stroke-width="1.45" stroke-linecap="round" stroke-linejoin="round"'
DESENHADOS = {
    'text.alignleft': (17, 14, f'<path {_T} d="M1.5 1.9h14M1.5 5.3h9M1.5 8.7h14M1.5 12.1h9"/>'),
    'text.magnifyingglass': (18, 15, f'<path {_T} d="M1.5 1.9h12.5M1.5 5.3h5M1.5 8.7h4M1.5 12.1h5"/><circle {_T} cx="11.6" cy="8.6" r="3.5"/><path {_T} d="m14.2 11.2 2.5 2.5"/>'),
    'doc.badge.plus': (17, 18, f'<path {_T} d="M8.2 16H4.1c-1.3 0-2-.7-2-2V3.6c0-1.3.7-2 2-2h3.8l5 5v2.2M7.9 1.9v3.4c0 .9.4 1.3 1.3 1.3h3.4M12.8 11.2v5.2M10.2 13.8h5.2"/>'),
}


def sf(nome, tam=14, cls=''):
    """Um SF Symbol no tamanho de fonte `tam` (o app usa 14 medium quase sempre)."""
    s = _svg(nome) or (DESENHADOS[nome] + (True,) if nome in DESENHADOS else None)
    if not s:
        print('  falta o símbolo', nome)
        return f'<i class="sf {cls}" data-sf="{nome}"></i>'
    w, h, corpo, medio = s
    k = tam / (14 if medio else 16)
    return (f'<svg class="sf {cls}" data-sf="{nome}" viewBox="0 0 {w} {h}" style="width:{w * k:.2f}px;height:{h * k:.2f}px" '
            f'aria-hidden="true">{corpo}</svg>')


def mat(nome, tam=20, cls=''):
    s = open(os.path.join(MAT, nome + '.svg')).read()
    d = re.search(r'<path d="([^"]+)"', s).group(1)
    return f'<svg class="mat {cls}" viewBox="0 -960 960 960" style="width:{tam}px;height:{tam}px" aria-hidden="true"><path d="{d}"/></svg>'


# Pasta dos grupos: o desenho do Vini (UI/FolderIcon.swift), fechada e aberta, lido do próprio código.
@functools.lru_cache(None)
def _pasta():
    src = open(os.path.join(AQUI, '..', '..', 'kite-browser', 'Sources', 'Kite', 'UI', 'FolderIcon.swift')).read() \
        if os.path.exists(os.path.join(AQUI, '..', '..', 'kite-browser')) else None
    if src is None:
        return open(os.path.join(AQUI, 'material', 'pasta.txt')).read().split('\n')
    def pts(nome):
        bloco = re.search(r'static let ' + nome + r': \[CGPoint\] = \[(.*?)\]', src, re.S).group(1)
        return [(float(a), float(b)) for a, b in re.findall(r'P\(([\d.]+), ([\d.]+)\)', bloco)]
    def caminho(p):
        d = f'M{p[0][0]} {p[0][1]}'
        for i in range(1, len(p) - 2, 3):
            d += f'C{p[i][0]} {p[i][1]} {p[i+1][0]} {p[i+1][1]} {p[i+2][0]} {p[i+2][1]}'
        return d + 'Z'
    fundo = caminho(pts('back')) + caminho(pts('hole'))
    linhas = [fundo, caminho(pts('frontClosed')), caminho(pts('frontOpen'))]
    open(os.path.join(AQUI, 'material', 'pasta.txt'), 'w').write('\n'.join(linhas))
    return linhas


def pasta(aberta=True):
    fundo, fechada, aberta_d = _pasta()
    # A tinta do folder.fill com 13 de fonte: 14,5 x 11,875 no quadro de 16.
    return (f'<svg class="pasta" viewBox="16.4351 30 164.4499 139.013" width="14.5" height="11.875" aria-hidden="true">'
            f'<path fill-rule="evenodd" d="{fundo}"/><path d="{aberta_d if aberta else fechada}"/></svg>')


def textos(k):
    pt = k == 'pt'
    L = lambda a, b: b if pt else a
    return dict(
        pinned=L('Pinned', 'Fixadas'), groups=L('Groups', 'Grupos'), newtab=L('New Tab', 'Nova Aba'),
        personal=L('Personal', 'Pessoal'), work=L('Work', 'Trabalho'),
        trip=L('Trip to Lisbon', 'Viagem a Lisboa'), hotels=L('Hotels in Lisbon', 'Hotéis em Lisboa'), rest=L('Restaurants', 'Restaurantes'),
        reading=L('Reading', 'Leitura'),
        ask=L('Ask anything', 'Pergunte algo'), noproj=L('No Project', 'Sem Projeto'), model=L('Opus · Medium', 'Opus · Médio'),
        sugere=[('text.alignleft', L('Summarize Page', 'Resumir Página')), ('checklist', L('Key Points and Next Steps', 'Pontos Principais e Próximos Passos')),
                ('text.magnifyingglass', L('Explain Selected Text', 'Explicar Texto Selecionado')), ('translate', L('Translate to English', 'Traduzir para Português'))],
        criar=L('Create Your Own…', 'Criar a Sua…'),
        prompt=L('Summarize this page', 'Resuma esta página'), thinking=L('Thinking…', 'Pensando…'),
        h=L('Apple Homepage Summary', 'Resumo da Página da Apple'),
        p=L('The Apple homepage is highlighting holiday shopping and its latest product lineup.',
            'A página da Apple destaca as compras de fim de ano e a linha nova de produtos.'),
        h2=L('Holiday Promotion', 'Promoção de Fim de Ano'),
        b=[L('**Last-minute gifts** section for holiday shopping.', 'Seção de **presentes de última hora** para o Natal.'),
           L('**Shop gifts** button right under the headline.', 'Botão **Comprar presentes** logo abaixo do título.')],
        h3=L('Featured Products', 'Produtos em Destaque'),
        b2=[L('**iPhone**, the most powerful lineup ever.', '**iPhone**, a linha mais poderosa até hoje.'),
            L('**AirPods Pro 3** with Active Noise Cancellation.', '**AirPods Pro 3** com Cancelamento Ativo de Ruído.')],
        # Notas do Meet
        meeting=L('Sprint Planning', 'Planejamento da Sprint'), feed='Feed', notes=L('Notes', 'Notas'), lang=L('Language', 'Idioma'),
        save=L('Save Notes', 'Salvar Notas'), summ=L('Summarize', 'Resumir'), shared=L('Shared Screen', 'Tela Compartilhada'),
        falas=[('Ana Souza', '#1e8e3e', '#ceead6', '#0d652d', L('Morning, everyone. Let’s start with the launch plan.', 'Bom dia, pessoal. Vamos começar pelo plano do lançamento.')),
               ('Bruno B.', '#1967d2', '#d2e3fc', '#174ea6', L('I finished the sign-in PR and sent it for review.', 'Terminei o PR do login e mandei para revisão.')),
               ('Carla', '#a142f4', '#e9d2fd', '#681da8', L('I will review it this afternoon.', 'Eu reviso hoje à tarde.'))],
        you=L('You', 'Você'), slide=L('Q1 Launch', 'Lançamento do T1'),
        slide_l=[L('Sign in with passkeys', 'Login com passkeys'), L('New onboarding', 'Onboarding novo'), L('Release on March 3', 'Lançamento em 3 de março')],
        # Perfis
        chat='Lia', msg=L('Here’s the Q3 plan, can you take a look?', 'Segue o plano do trimestre, consegue dar uma olhada?'),
        doc=L('Q3 Plan', 'Plano do Trimestre'), docsub='Google Docs', today=L('Today', 'Hoje'),
        reply=L('Sure, opening it now', 'Claro, já vou abrir'), typemsg=L('Type a message', 'Digite uma mensagem'),
        doc_h=L('Q3 Plan', 'Plano do Trimestre'), doc_s=L('Goals', 'Metas'),
        doc_p=[L('Ship the new sign-in to every customer by August.', 'Levar o login novo para todos os clientes até agosto.'),
               L('Cut onboarding time in half with the guided setup.', 'Reduzir pela metade o tempo do onboarding com a configuração guiada.'),
               L('Hire two engineers for the mobile team.', 'Contratar duas pessoas para o time de mobile.')],
        menus=L(['File', 'Edit', 'View', 'Insert', 'Format', 'Tools'], ['Arquivo', 'Editar', 'Ver', 'Inserir', 'Formatar', 'Ferramentas']),
        share=L('Share', 'Compartilhar'),
        # Ler Depois
        later=L('Read Later', 'Ler Depois'), buy=L('Buy Later', 'Comprar Depois'), done=L('Completed', 'Concluídas'),
        rl=[('Kite - Wikipedia', 'wikipedia', L('now', 'agora')), ('How WebKit renders a page', 'verge', '2d'), ('The Lisbon food guide', 'timeout', '5d')],
        # Privada
        private=L('Private Window', 'Janela Privada'), nothing=L('Nothing is saved', 'Nada fica salvo'),
        locked=L('Private Windows Locked', 'Janelas Privadas Bloqueadas'), touch=L('They show with Touch ID', 'Aparecem com o Touch ID'),
        unlock=L('Unlock', 'Desbloquear'),
        # A janela do macOS que pede a digital (LAContext), com o motivo que o PrivateLock manda.
        sis=L('“Savanna” is trying to show private windows.', '“Savanna” está tentando mostrar as janelas privadas.'),
        sis_d=L('Touch ID or enter your password to allow this.', 'Use o Touch ID ou digite a senha para permitir.'),
        sis_b=[L('Use Password…', 'Usar Senha…'), L('Cancel', 'Cancelar')],
        # Anúncios
        secure=L('Secure Connection', 'Conexão Segura'), zoom='Zoom', dark=L('Dark Mode', 'Modo Escuro'), ads=L('Block Ads', 'Bloquear Anúncios'),
        js='JavaScript', notif=L('Notifications', 'Notificações'), camera=L('Camera', 'Câmera'), mic=L('Microphone', 'Microfone'), askp=L('Ask', 'Perguntar'),
        most=L('Most Read', 'Mais Lidas'), mostl=L(['Ferry fares drop for students', 'A new museum opens on the hill', 'Rain returns this weekend', 'The best bakeries by the river'], ['Passagem de balsa cai para estudantes', 'Museu novo abre no morro', 'Chuva volta no fim de semana', 'As melhores padarias da orla']), ad=L('Advertisement', 'Publicidade'),
        news=L('The Morning Ledger', 'O Diário da Manhã'), sections=L(['World', 'Business', 'Tech', 'Science', 'Culture'], ['Mundo', 'Economia', 'Tecnologia', 'Ciência', 'Cultura']),
        headline=L('City plans a car-free waterfront by 2028', 'Cidade planeja orla sem carros até 2028'),
        dek=L('The proposal adds bike lanes, trams and a park along four kilometers of the river.', 'A proposta cria ciclovias, bondes e um parque em quatro quilômetros do rio.'),
        by=L('By Marta Ribeiro · 6 min read', 'Por Marta Ribeiro · 6 min de leitura'),
        body=[L('The council approved the first phase on Tuesday, after two years of public hearings and a vote that split the old neighborhoods by the river.',
                'A câmara aprovou a primeira fase na terça, depois de dois anos de audiências públicas e de uma votação que dividiu os bairros antigos à beira do rio.'),
              L('Trams would run every six minutes, and the avenue would keep one lane for deliveries before ten in the morning.',
                'Os bondes passariam a cada seis minutos, e a avenida manteria uma faixa para entregas até as dez da manhã.')],
        # Memória
        mem=L('Memory', 'Memória'), now=L('Savanna Now', 'Savanna Agora'), of=L('of', 'de'), pages=L('Pages, Network and Graphics', 'Páginas, Rede e Imagem'),
        loaded=L('Loaded Tabs', 'Abas Carregadas'), hib=L('hibernated today', 'hibernadas hoje'), free=L('Free Up Memory', 'Liberar Memória'),
        search=L('Search Features', 'Buscar Recursos'),
        cats=[('memorychip', L('Memory', 'Memória'), '3 / 3'), ('globe', L('Navigation', 'Navegação'), '13 / 13'), ('sparkle', 'IA' if pt else 'AI', '11 / 13'),
              ('lock', L('Privacy and P…', 'Privacidade e…'), '7 / 8'), ('video', L('Video and…', 'Vídeo e…'), '10 / 10'),
              ('captions.bubble', L('Meetings and…', 'Reuniões e…'), '6 / 6'), ('checklist', L('Productivity', 'Produtividade'), '4 / 5'), ('curlybraces', L('For Developers', 'Para Devs'), '2 / 3')],
        feats=L('Features', 'Recursos'), memlimit=L('Memory Limit', 'Limite de Memória'),
        memlimit_d=L('Measures Savanna every minute and hibernates idle tabs when it goes over the maximum memory',
                     'Mede o Savanna a cada minuto e hiberna as abas paradas quando passa da memória máxima'),
        bgtabs=L('Background Tabs', 'Abas em Segundo Plano'), bgtabs_d=L('A tab opened with ⌘ loads in the background', 'Uma aba aberta com ⌘ carrega em segundo plano'),
    )


def md(s):
    return re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', E(s))


ROTEIROS = json.load(open(os.path.join(AQUI, '..', 'cenas', 'roteiros.json')))

TINT = {'personal': '#4f82ee', 'work': '#ec8a3c', 'private': '#7C5CFF'}
FAV = lambda p, n: f'<img class="fav" src="{p}cenas/fav/{n}.png" alt="" width="16" height="16">'


def sidebar(p, t, perfil, itens, cls='', id_=''):
    """A barra lateral: botões da janela, nome do perfil, seções, abas, pastas e Nova Aba, como na SidebarView."""
    linhas, n_aba = [], -1
    for it in itens:
        tipo = it[0]
        if tipo == 'sec':
            linhas.append(f'<li class="sec">{E(it[1])}</li>')
        elif tipo == 'gap':
            linhas.append('<li class="gap"></li>')
        elif tipo == 'tab':
            _, fav, nome, nivel, flags = (it + ({},))[:5]
            c = ' '.join(['tab'] + [f for f in ('sel', 'sleep', 'out') if flags.get(f)])
            d = ''.join(f' data-{a}="{v}"' for a, v in flags.get('data', {}).items())
            n_aba += 1
            fx = sf('xmark', 10, 'x')
            linhas.append(f'<li class="{c}"{d} style="--lv:{nivel};--i:{n_aba}">{FAV(p, fav)}<span>{E(nome)}</span>{fx}</li>')
        elif tipo == 'pasta':
            _, nome, n, nivel = it
            linhas.append(f'<li class="grp" style="--lv:{nivel}">{pasta(True)}<span>{E(nome)}</span><em>{n}</em>{sf("chevron.down", 10, "chev")}</li>')
    linhas.append(f'<li class="nova">{sf("plus", 12)}<span>{E(t["newtab"])}</span>{sf("folder.badge.plus", 14, "r1")}{sf("sparkles.rectangle.stack", 14, "r2")}</li>')
    dots = ''.join(f'<i style="--d:{c}"></i>' for c in ('#5b86e5', '#ec8a3c', '#8a5cd0', '#c9ccd3'))
    nomep = f'<b class="pname">{E(perfil)}</b>'
    return (f'<aside class="sb {cls}"{id_}><div class="lights"><i></i><i></i><i></i></div>{nomep}'
            f'<ul class="list">{"".join(linhas)}</ul><div class="dots">{dots}</div></aside>')


ICONES_TOPO = ['square.and.pencil', 'bookmark', 'checklist', 'list.star', 'calendar', 'web.camera', 'sparkle']


# As peças do topo que um roteiro usa: o nome delas (data-n) e o que ligam.
PECAS_TOPO = {'sparkle': 'data-n="ia" data-on="painel:on"', 'bookmark': 'data-n="lista" data-on="aberta:on"'}


def topo(endereco, icones=ICONES_TOPO, ativo=None, extra=''):
    """A barra do topo: barra lateral, voltar, avançar, recarregar, endereço e os botões da direita."""
    dir_ = ''.join(f'<span class="ib{" on" if n == ativo else ""}" {PECAS_TOPO.get(n, "")}>{sf(n, 14)}</span>' for n in icones)
    # Um endereço, ou o de antes e o de depois de uma marca.
    if isinstance(endereco, tuple):
        antes, marca, depois = endereco
        url = f'<span class="url" data-quando="!{marca}">{E(antes)}</span><span class="url" data-quando="{marca}">{E(depois)}</span>'
        endereco = antes
    else:
        url = f'<span class="url">{E(endereco)}</span>'
    return (f'<div class="tbar"><div class="lf"><span class="ib on sbt">{sf("sidebar.left", 14)}</span><span class="ib bk">{sf("chevron.left", 14)}</span>'
            f'<span class="ib">{sf("chevron.right", 14)}</span><span class="ib">{sf("arrow.clockwise", 14)}</span></div>'
            f'<div class="addr" data-on="sobre:hov"><span class="lk" data-n="cadeado" data-on="menu:aberto">{sf("lock.fill", 11, "l1")}{sf("info.circle", 14, "l2")}</span>{url}'
            f'<span class="full"><i>https://</i>{E(endereco)}<i>/</i></span></div>{extra}'
            f'<div class="rt">{dir_}</div></div>')


def janela(cls, tinta, lateral, endereco, pagina, painel='', W=1440, H=900, icones=ICONES_TOPO, ativo=None, sobre='', extra='', on=''):
    return (f'<div class="win {cls}" data-on="{on}" style="--tint:{tinta};width:{W}px;height:{H}px">{lateral}'
            f'<div class="main">{topo(endereco, icones, ativo, extra)}<div class="pg">{pagina}</div></div>{painel}{sobre}</div>')


def apple(p, estreito=False):
    return (f'<div class="pgimg apple"><img class="wide" src="{p}cenas/apple-largo.webp" alt="" width="1176" height="848">'
            f'<img class="narrow" src="{p}cenas/apple-estreito.webp" alt="" width="736" height="848"></div>')


CUR = '<i class="ring"></i><i class="cur"><svg viewBox="0 0 24 32" aria-hidden="true"><path d="M3.5 2.5v22.2l5.3-5.1 3.6 8.4 3.9-1.7-3.6-8.2h7.4z"/></svg></i>'


def sidebar_pessoal(t, sel='apple', on=''):
    """As abas do perfil Pessoal. `on` vale para todas menos a selecionada."""
    itens = [('sec', t['pinned']), ('tab', 'gmail', 'Inbox', 0), ('tab', 'calendar', 'Calendar', 0), ('tab', 'whatsapp', 'WhatsApp', 0),
             ('sec', t['groups']),
             ('pasta', t['trip'], 4, 0), ('tab', 'booking', t['hotels'], 1), ('tab', 'maps', 'Google Maps', 1),
             ('pasta', t['rest'], 2, 1), ('tab', 'timeout', 'Time Out Lisbon', 2), ('tab', 'tripadvisor', 'Tripadvisor', 2),
             ('pasta', t['reading'], 2, 0), ('tab', 'verge', 'The Verge', 1), ('tab', 'medium', 'Medium', 1),
             ('gap',),
             ('tab', 'apple', 'Apple', 0), ('tab', 'wikipedia', 'Wikipedia', 0), ('tab', 'youtube', 'YouTube', 0),
             ('tab', 'nyt', 'The New York Times', 0)]
    return [it + ({'sel': True} if it[1] == sel else {'data': {'on': on}} if on else {},) if it[0] == 'tab' else it for it in itens]


def painel_ia(p, t, icon_claude):
    """O painel de IA como na AIPanelView: cabeçalho sem avatar, sugestões da página, a página como anexo da pergunta e,
    embaixo do campo, a pasta, o modelo e o anel de uso."""
    pr = t['prompt']
    resp = (f'<div class="who">{icon_claude}<b>Claude</b></div>'
            f'<div class="reason">{sf("ellipsis", 13, "ell")}<span>{E(t["thinking"])}</span></div>'
            f'<div class="md"><h3 style="--i:0">{E(t["h"])}</h3><p style="--i:1">{E(t["p"])}</p><h4 style="--i:2">{E(t["h2"])}</h4><ul style="--i:3">'
            + ''.join(f'<li>{md(x)}</li>' for x in t['b']) + '</ul></div>')
    pagina = f'<span class="pl">{FAV(p, "apple")}</span><span class="ct"><b>Apple</b><small>www.apple.com</small></span>'
    sugere = ''.join(f'<li>{sf(s, 14)}<span>{E(n)}</span></li>' for s, n in t['sugere']) + f'<li class="mu">{sf("plus", 14)}<span>{E(t["criar"])}</span></li>'
    return (f'<div class="spanel ai"><div class="sh"><span class="ib">{sf("sidebar.right", 14)}</span><span class="prov">{icon_claude.replace("16px", "18px")}<b>Claude</b>{sf("chevron.down", 10)}</span>'
            f'<span class="sp"></span><span class="ib">{sf("clock.arrow.circlepath", 14)}</span><span class="ib nc">{sf("square.and.pencil", 14)}</span></div>'
            f'<div class="chat"><ul class="sug">{sugere}</ul><div class="chip env">{pagina}</div><p class="ububble">{E(pr)}</p><div class="ans">{resp}</div></div>'
            f'<div class="composer" data-on="foco:focus pronto:ready"><div class="chip">{pagina}{sf("xmark", 14, "cx")}</div>'
            f'<div class="in" data-n="campo"><span class="typed vazio" data-n="pergunta" data-texto="{E(pr)}" data-quando="!enviou"></span><i class="caret"></i><span class="ph">{E(t["ask"])}</span></div>'
            f'<div class="tools">{sf("paperclip", 14)}{sf("text.bubble", 14)}{sf("doc.badge.plus", 14, "volta")}<span class="sp"></span>{sf("mic", 14)}<span class="send" data-n="enviar">{sf("arrow.up", 14)}</span></div></div>'
            f'<div class="foot"><span>{sf("folder.fill", 12)}{E(t["noproj"])}{sf("chevron.down", 10)}</span><span class="sp"></span><span>{E(t["model"])}{sf("chevron.down", 10)}</span><i class="anel"></i></div></div>')


def claude_logo():
    s = open(os.path.join(AQUI, '..', '..', 'kite-browser', 'Resources', 'Logos', 'claude.svg')).read() \
        if os.path.exists(os.path.join(AQUI, '..', '..', 'kite-browser', 'Resources', 'Logos', 'claude.svg')) else open(os.path.join(MAT, 'claude.svg')).read()
    d = re.search(r'<path d="([^"]+)"', s).group(1)
    open(os.path.join(MAT, 'claude.svg'), 'w').write(f'<svg viewBox="0 0 24 24"><path d="{d}"/></svg>')
    return f'<svg class="claude" viewBox="0 0 24 24" style="width:16px;height:16px" aria-hidden="true"><path d="{d}"/></svg>'


def meet_pagina(t):
    gente = ''.join(
        f'<div class="mtile" data-on="vivo{n}:speak"><b style="--bg:{bg};--fg:{fg}">{"".join(w[0] for w in nome.split()[:2])}</b><span>{E(nome)}</span><i class="talk">{mat("mic", 14)}</i></div>'
        for n, (nome, _, bg, fg, _) in enumerate(t['falas']))
    slide = (f'<div class="present"><div class="slide"><h5>{E(t["slide"])}</h5>' + ''.join(f'<p><i></i>{E(x)}</p>' for x in t['slide_l'])
             + f'</div><span class="lbl">Bruno B.</span><i class="flash" data-on="flash:on"></i></div>')
    cap = '<div class="caps">' + ''.join(
        f'<div class="cap" data-on="vivo{n}:on"><b class="cav" style="--bg:{bg};--fg:{fg}">{"".join(w[0] for w in nome.split()[:2])}</b>'
        f'<div><span class="cn">{E(nome)}</span><p class="ctx" data-n="texto{n}" data-por="palavra" data-texto="{E(fala)}"></p></div></div>'
        for n, (nome, _, bg, fg, fala) in enumerate(t['falas'])) + '</div>'
    bar = (f'<div class="bar"><span class="clock">10:02 | {E(t["meeting"])}</span><div class="btns">'
           f'<i>{mat("mic", 20)}</i><i>{mat("videocam", 20)}</i><i class="cc">{mat("closed_caption", 20)}</i><i>{mat("mood", 20)}</i>'
           f'<i>{mat("present_to_all", 20)}</i><i>{mat("back_hand", 20)}</i><i>{mat("more_vert", 20)}</i><i class="hang">{mat("call_end", 20)}</i></div>'
           f'<div class="rbtns">{mat("info", 20)}{mat("chat", 20)}</div></div>')
    return f'<div class="meet"><div class="stage">{slide}<div class="strip">{gente}</div></div>{cap}{bar}</div>'


def painel_meet(p, t):
    cards = ''.join(
        f'<li class="mrow" data-on="fala{n}:in vivo{n}:live"><b class="mav" style="--bg:{bg};--fg:{fg}">{"".join(w[0] for w in nome.split()[:2])}</b>'
        f'<div><div class="mh"><span style="color:{cor}">{E(nome)}</span><span class="sp"></span>{sf("waveform", 10, "wave")}<time>10:02:{14 + n * 9:02d}</time></div>'
        f'<p data-n="texto{n}" data-por="palavra" data-texto="{E(fala)}"></p></div></li>' for n, (nome, cor, bg, fg, fala) in enumerate(t['falas']))
    shot = (f'<li class="mshot" data-on="foto:in"><div class="mh">{sf("rectangle.on.rectangle", 12, "ric")}<b>{E(t["shared"])}</b><span class="sp"></span><time>10:02:31</time></div>'
            f'<div class="thumb"><div class="slide"><h5>{E(t["slide"])}</h5>' + ''.join(f'<p><i></i>{E(x)}</p>' for x in t['slide_l']) + '</div></div></li>')
    cards = cards.replace('<li class="mrow" data-on="fala2:in', shot + '<li class="mrow" data-on="fala2:in', 1)
    return (f'<div class="spanel meetp"><div class="sh">{sf("record.circle", 14, "rec first")}<b class="ttl">{E(t["meeting"])}</b><span class="sp"></span>'
            f'<span class="ib snap" data-n="print">{sf("camera.viewfinder", 14)}</span><span class="ib">{sf("pause.fill", 14)}</span><span class="ib">{sf("arrow.clockwise", 14)}</span>'
            f'<span class="ib">{sf("rectangle.inset.topright.filled", 14)}</span><span class="ib">{sf("xmark", 14)}</span></div>'
            f'<div class="segrow"><div class="seg"><span class="on">{E(t["feed"])}</span><span>{E(t["notes"])}</span></div><span class="sp"></span>'
            f'<span class="dd">{E(t["lang"])}{sf("chevron.down", 9)}</span></div>'
            f'<ul class="mfeed">{cards}</ul>'
            f'<div class="mact"><span class="kb">{sf("square.and.arrow.down", 14)}{E(t["save"])}</span><span class="dd big">{E(t["summ"])}{sf("chevron.down", 9)}</span></div></div>')


def whatsapp(p, t):
    return (f'<div class="wa"><div class="wah"><b class="wav">L</b><div><b>{E(t["chat"])}</b><small>online</small></div></div>'
            f'<div class="wab"><span class="day">{E(t["today"])}</span>'
            f'<div class="msg in"><div class="lpv"><i class="dic"></i><div><b>{E(t["doc"])}</b><small>docs.google.com</small></div></div>'
            f'<p>{E(t["msg"])}<br><a class="lnk" data-n="link">https://docs.google.com/document/d/1Qx…/edit?authuser=lia@acme.com</a></p><time>10:41</time></div>'
            f'</div><div class="waf"><span>{E(t["typemsg"])}</span></div></div>')


def docs(p, t):
    menus = ''.join(f'<span>{E(m)}</span>' for m in t['menus'])
    corpo = ''.join(f'<p>{E(x)}</p>' for x in t['doc_p'])
    return (f'<div class="gd"><div class="gdh"><i class="dic big"></i><div><b>{E(t["doc"])}</b><nav>{menus}</nav></div><span class="sp"></span>'
            f'<span class="share">{E(t["share"])}</span><b class="gav">V</b></div><div class="gtb"></div>'
            f'<div class="gpage"><div class="h1">{E(t["doc_h"])}</div><h2>{E(t["doc_s"])}</h2>{corpo}</div></div>')


def noticias(t):
    secs = ''.join(f'<span>{E(s)}</span>' for s in t['sections'])
    return (f'<div class="news"><div class="nh"><b>{E(t["news"])}</b><nav>{secs}</nav></div>'
            f'<div class="ad topo" data-a="0"><span>{E(t["ad"])}</span></div>'
            f'<article><div class="h1">{E(t["headline"])}</div><p class="dek">{E(t["dek"])}</p><p class="by">{E(t["by"])}</p>'
            f'<div class="photo"></div><p>{E(t["body"][0])}</p><div class="ad mid" data-a="1"><span>{E(t["ad"])}</span></div><p>{E(t["body"][1])}</p></article>'
            f'<aside class="col"><div class="ad lado" data-a="2"><span>{E(t["ad"])}</span></div><h6>{E(t["most"])}</h6><ol>'
            + ''.join(f'<li>{E(x)}</li>' for x in t['mostl']) + '</ol></aside></div>')


def menu_site(p, t):
    def row(sym, nome, on=None, extra=''):
        tg = f'<i class="tg{" on" if on else ""}"></i>' if on is not None else extra
        return f'<div class="row" data-r="{sym}"><span class="ric">{sf(sym, 14)}</span><span>{E(nome)}</span><span class="sp"></span>{tg}</div>'
    zoom = f'<span class="zm">{sf("minus", 12)}<b>100%</b>{sf("plus", 12)}</span>'
    return (f'<div class="smenu" data-on="menu:on"><div class="smh"><img src="{p}cenas/fav/news.png" alt="" width="20" height="20"><div><b>morningledger.com</b>'
            f'<small>{sf("lock.fill", 9)}{E(t["secure"])}</small></div></div><hr>'
            + row('magnifyingglass', t['zoom'], None, zoom) + '<hr>'
            + row('moon', t['dark'], False)
            + f'<div class="row ads" data-hover data-on="ligado:on"><span class="ric">{sf("hand.raised", 14, "off")}{sf("hand.raised.fill", 14, "onn")}</span><span>{E(t["ads"])}</span><span class="sp"></span><i class="tg" data-n="chave"></i></div>'
            + row('curlybraces', t['js'], True) + '<hr>'
            + ''.join(row(sym, nome, None, f'<span class="ask">{E(t["askp"])}{sf("chevron.down", 9)}</span>')
                      for sym, nome in (('bell', t['notif']), ('video', t['camera']), ('mic', t['mic']))) + '</div>')


def digital():
    """A digital do Touch ID com cada linha num caminho, para a leitura acender uma de cada vez, de baixo para cima."""
    w, h, corpo, _ = _svg('touchid')
    linhas = ['M' + x.strip() for x in re.search(r' d="([^"]+)"', corpo).group(1).split('M') if x.strip()]
    ys = [max(float(y) for y in re.findall(r'[\d.]+ ([\d.]+)', d)) for d in linhas]
    ordem = sorted(range(len(linhas)), key=lambda i: -ys[i])
    cam = lambda c: ''.join(f'<path style="--i:{ordem.index(i)}" d="{d}"/>' for i, d in enumerate(linhas)) if c else ''.join(f'<path d="{d}"/>' for d in linhas)
    return f'<svg class="dig" viewBox="0 0 {w} {h}" aria-hidden="true"><g class="d0">{cam(0)}</g><g class="d1">{cam(1)}</g></svg>'


def janela_sistema(p, t):
    """O pedido da digital do macOS, por cima da janela."""
    return (f'<div class="sis" data-on="pede:on lendo:lendo leu:leu"><div class="sdg">{digital()}<i class="slz"></i><img src="{p}icon-192.png" alt=""></div>'
            f'<b>{E(t["sis"])}</b><small>{E(t["sis_d"])}</small>' + ''.join(f'<span class="sbt2">{E(x)}</span>' for x in t['sis_b']) + '</div>')


def lock_screen(p, t):
    return (f'<div class="lockscr" data-on="tranca:on"><span class="lkc" data-on="abriu:abriu">{sf("lock.fill", 24, "l1")}{sf("lock.open.fill", 24, "l2")}</span>'
            f'<b>{E(t["locked"])}</b><small>{E(t["touch"])}</small><span class="unl" data-n="desbloquear">{sf("touchid", 14)}{E(t["unlock"])}</span></div>{janela_sistema(p, t)}')


def ajustes(t):
    cats = ''.join(f'<li class="{"on" if i == 0 else ""}">{sf(s, 14)}<span>{E(n)}</span><em>{c.replace(" / ", " " + t["of"] + " ")}</em></li>'
                   for i, (s, n, c) in enumerate(t['cats']))
    return (f'<div class="sets"><div class="stl"><div class="lights gray"><i></i><i></i><i></i></div></div>'
            f'<div class="sside"><div class="srch">{sf("magnifyingglass", 13)}<span>{E(t["search"])}</span></div><ul>{cats}</ul></div>'
            f'<div class="sbody"><h6>{E(t["mem"])}</h6><div class="scard"><div class="lr"><span>{E(t["now"])}</span><span class="sp"></span><b class="gb" data-n="numeros" data-de="2.4" data-ate="0.7" data-casas="1" data-modelo="{{}} GB">2.4 GB</b>'
            f'<span class="of">&nbsp;{E(t["of"])} 6 GB</span></div><div class="mbar"><i data-on="livre:livre"></i></div>'
            f'<div class="lr"><span>{E(t["pages"])}</span><span class="sp"></span><b class="wk" data-n="numeros" data-de="1.9" data-ate="0.4" data-casas="1" data-modelo="{{}} GB">1.9 GB</b></div>'
            f'<div class="lr"><span>{E(t["loaded"])}</span><span class="sp"></span><b class="lt" data-n="numeros" data-de="13" data-ate="1" data-modelo="{{}} {E(t["of"])} 13">13 {E(t["of"])} 13</b><span class="hb" data-on="livre:on">&nbsp;· <i data-n="numeros" data-de="0" data-ate="12">0</i> {E(t["hib"])}</span></div>'
            f'<div class="lr fim"><span class="kb fr" data-n="liberar">{E(t["free"])}</span></div></div>'
            f'<h6>{E(t["feats"])}</h6><div class="scard"><div class="fr2"><span class="fic">{sf("memorychip", 14)}</span><div><b>{E(t["memlimit"])}</b><small>{E(t["memlimit_d"])}</small></div><i class="tg on"></i></div>'
            f'<div class="fr2"><span class="fic">{sf("square.on.square", 14)}</span><div><b>{E(t["bgtabs"])}</b><small>{E(t["bgtabs_d"])}</small></div><i class="tg on"></i></div></div></div></div>')


def replay(k, cena):
    # Ícone reload do Tabler, como os outros da página.
    nome = 'Replay' if k == 'en' else 'Ver de Novo'
    # No lado direito destas duas ficam o campo da IA e os botões do Notas do Meet.
    lado = ' esq' if cena in ('ai', 'meet') else ''
    return (f'<button class="replay{lado}" type="button" aria-label="{nome}" title="{nome}"><svg viewBox="0 0 24 24" aria-hidden="true">'
            '<path d="M19.933 13.041a8 8 0 1 1 -9.925 -8.788c3.899 -1 7.935 1.007 9.425 4.747"/><path d="M20 4v5h-5"/></svg></button>')


def cena(nome, k, p, botao=True, tam=None):
    """Uma cena: a janela e a câmera (x, y, largura e altura do recorte, em pontos). Com `tam`, a janela inteira nesse
    tamanho, sem recorte: é o que o filme usa (tools/filme), que tem a própria câmera."""
    t = textos(k)
    claude = claude_logo()
    if nome == 'ai':
        W, H = tam or (1440, 540)
        jan = janela('pessoal', TINT['personal'], sidebar(p, t, t['personal'], sidebar_pessoal(t)), 'www.apple.com', apple(p),
                     painel_ia(p, t, claude), W, H, on='painel:panel-on enviou:enviou resposta:resposta')
        cam = (1440 - 864, 0, 864, 540)
    elif nome == 'meet':
        W, H = tam or (1360, 540)
        side = sidebar(p, t, t['work'], [('sec', t['pinned']), ('tab', 'gmail', 'Inbox', 0, {}), ('tab', 'calendar', 'Calendar', 0, {}),
                                          ('sec', t['groups']), ('tab', 'meet', 'Meet - ' + t['meeting'], 0, {'sel': True})])
        jan = janela('pessoal panel-on', TINT['personal'], side, 'meet.google.com', meet_pagina(t), painel_meet(p, t), W, H)
        cam = (264, 0, 1096, 540)
    elif nome == 'profiles':
        W, H = tam or (864, 540)
        pes = sidebar(p, t, t['personal'], [('sec', t['pinned']), ('tab', 'gmail', 'Inbox', 0, {}), ('tab', 'calendar', 'Calendar', 0, {}),
                                             ('tab', 'whatsapp', 'WhatsApp', 0, {'sel': True}), ('sec', t['groups']), ('pasta', t['trip'], 2, 0),
                                             ('tab', 'booking', t['hotels'], 1, {}), ('tab', 'maps', 'Google Maps', 1, {}), ('gap',),
                                             ('tab', 'youtube', 'YouTube', 0, {})], 'p1', ' style="--tint:#4f82ee"')
        tra = sidebar(p, t, t['work'], [('sec', t['pinned']), ('tab', 'gmail', 'Inbox', 0, {}), ('tab', 'notion', 'Notion', 0, {}),
                                        ('tab', 'calendar', 'Calendar', 0, {}), ('sec', t['groups']), ('pasta', 'Sprint', 2, 0),
                                        ('tab', 'github', 'GitHub', 1, {}), ('tab', 'meet', 'Google Meet', 1, {}), ('gap',),
                                        ('tab', 'docs', t['doc'] + ' - Google Docs', 0, {'sel': True, 'out': True, 'data': {'on': '!aba:out'}})], 'p2', ' style="--tint:#ec8a3c"')
        lat = f'<div class="sbs">{pes}{tra}<div class="lights"><i></i><i></i><i></i></div></div>'
        pag = f'{whatsapp(p, t)}{docs(p, t)}'
        jan = janela('pessoal prof', TINT['personal'], lat, ('web.whatsapp.com', 'trabalho', 'docs.google.com'), pag, '', W, H, on='trabalho:trab')
        cam = (0, 0, 864, 540)
    elif nome == 'later':
        W, H = tam or (864, 540)
        side = sidebar(p, t, t['personal'], [('sec', t['pinned']), ('tab', 'gmail', 'Inbox', 0, {}), ('tab', 'calendar', 'Calendar', 0, {}),
                                             ('tab', 'whatsapp', 'WhatsApp', 0, {}), ('sec', t['groups']), ('pasta', t['reading'], 2, 0),
                                             ('tab', 'verge', 'The Verge', 1, {}), ('tab', 'medium', 'Medium', 1, {}), ('gap',),
                                             ('tab', 'wikipedia', 'Kite - Wikipedia', 0, {'sel': True, 'data': {'on': 'guardou:out'}}),
                                             ('tab', 'apple', 'Apple', 0, {'data': {'on': 'guardou:sel'}})])
        rows = ''.join(f'<li class="rl{" novo" if i == 0 else ""}" data-on="{("guardou:in", "", "leu:done saiu:bye")[i]}"><span class="ck"{' data-n="item"' if i == 2 else ''}>{sf("circle", 16, "c0")}{sf("checkmark.circle.fill", 16, "c1")}</span>'
                       f'{FAV(p, f)}<span class="tt">{E(n)}</span><time>{E(d)}</time></li>' for i, (n, f, d) in enumerate(t['rl']))
        drop = (f'<div class="drop rlp" data-on="aberta:on"><div class="dh"><b>{E(t["later"])}</b><em data-quando="!guardou">2</em><em data-quando="guardou !saiu">3</em><em data-quando="saiu">2</em><span class="sp"></span><span class="ib plus" data-n="mais">{sf("plus", 14)}</span>'
                f'<span class="ib">{sf("trash", 14)}</span></div><div class="seg wide"><span class="on">{E(t["later"])}</span><span>{E(t["buy"])}</span></div>'
                f'<ul>{rows}</ul><div class="dn" data-on="saiu:in"><span>{E(t["done"])}</span>{sf("chevron.right", 10)}<span class="sp"></span><em>1</em></div></div>')
        pag = f'<div class="pgimg wiki"><img src="{p}cenas/wiki-kite.webp" alt="" width="1176" height="848"></div><div class="pgimg ap" data-on="guardou:in">{apple(p)}</div>'
        jan = janela('pessoal rlw', TINT['personal'], side, ('en.wikipedia.org', 'guardou', 'www.apple.com'), pag, '', W, H, sobre=drop)
        cam = (0, 0, 864, 540)
    elif nome == 'lock':
        W, H = tam or (760, 522)
        side = (f'<aside class="sb priv"><div class="lights"><i></i><i></i><i></i></div><div class="phead"><span class="pav">{sf("eye.slash.fill", 13)}</span>'
                f'<div><b>{E(t["private"])}</b><small>{E(t["nothing"])}</small></div><span class="sp"></span><span class="ib lockb" data-n="trancar">{sf("lock", 13)}</span></div>'
                f'<ul class="list"><li class="tab sel">{FAV(p, "apple")}<span>Apple</span>{sf("xmark", 10, "x")}</li>'
                f'<li class="nova">{sf("plus", 12)}<span>{E(t["newtab"])}</span></li></ul></aside>')
        side = side.replace('<li class="tab sel">' + FAV(p, "apple"), '<li class="tab sel">' + sf("globe", 14, "gl"))
        pag = f'<div class="pgimg priv"><img src="{p}cenas/apple-privada.webp" alt="" width="1200" height="848"></div>'
        jan = janela('privada', TINT['private'], side, 'www.apple.com', pag, '', W, H, icones=[], sobre=lock_screen(p, t))
        cam = (0, 0, 760, 522)
    elif nome == 'ads':
        W, H = tam or (760, 522)
        side = sidebar(p, t, t['personal'], [('sec', t['pinned']), ('tab', 'gmail', 'Inbox', 0, {}), ('tab', 'calendar', 'Calendar', 0, {}),
                                             ('sec', t['groups']), ('tab', 'news', 'The Morning Ledger' if k == 'en' else 'O Diário da Manhã', 0, {'sel': True})])
        jan = janela('pessoal adsw', TINT['personal'], side, 'morningledger.com', noticias(t), '', W, H, icones=['bookmark', 'sparkle'], sobre=menu_site(p, t), on='limpa:blocked')
        cam = (0, 0, 760, 522)
    elif nome == 'memory':
        W, H = tam or (1440, 900)
        side = sidebar(p, t, t['personal'], sidebar_pessoal(t, on='livre:sleep'))
        jan = janela('pessoal', TINT['personal'], side, 'www.apple.com', apple(p), '', W, H, sobre=ajustes(t))
        cam = (0, 0, 1440, 900)
    else:
        return ''
    x, y, w, h = (0, 0, W, H) if tam else cam
    # Recorte sem os botões da janela: o mesmo canto, na página, dos recortes de 864 ao lado.
    canto = f'--rp:{round(26 * w / 864)};' if x and w != 864 else ''
    return (f'<figure class="sv" data-cena="{nome}" data-roteiro="{E(json.dumps(ROTEIROS[nome], separators=(",", ":")))}" style="--cw:{w};--ch:{h};{canto}aspect-ratio:{w}/{h}">'
            f'<div class="sv-in" aria-hidden="true" style="width:{w}px;height:{h}px"><div class="camv" style="transform:translate({-x}px,{-y}px)">{jan}</div>{CUR}</div>{replay(k, nome) if botao else ""}</figure>')


POR_PRINT = {'03-ia': 'ai', '10-memoria': 'memory', '11-notas-meet': 'meet', '02b-perfis': 'profiles',
             '04-grupos': 'later', '09b-privada-trancada': 'lock', '07-bloqueio': 'ads'}


def pagina(nome, k):
    """A cena sozinha numa página (cenas/<nome>.<idioma>.html): enche a janela e não usa nada do site. Toca uma vez, ou
    duas com `?vezes=2`, e para, avisando com o evento cena-fim, como nas Novidades do navegador. Sem o botão de ver de novo."""
    return f'''<!DOCTYPE html>
<html lang="{'en' if k == 'en' else 'pt-BR'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<title>{nome}</title>
<link rel="stylesheet" href="cenas.css">
<style>html,body{{margin:0;height:100%}}body{{display:grid;place-items:center;overflow:hidden}}
.sv{{border-radius:0;width:min(100vw,100vh*var(--cw)/var(--ch))}}</style>
</head>
<body>
{cena(nome, k, '../', botao=False)}
<script>var v=new URLSearchParams(location.search).get('vezes');if(v)document.querySelector('.sv').dataset.vezes=v</script>
<script src="motor.js"></script>
</body>
</html>
'''
