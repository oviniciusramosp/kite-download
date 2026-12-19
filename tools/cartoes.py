# Palcos dos cartões numerados, desenhados em HTML e SVG com as medidas do código do Kite (kite-browser,
# Sources/Kite/UI): barras de 36, botões de ícone de 32 (28 dentro da barra de endereço), menu de 320 com raio 20,
# player de 344 com raio 28, painel da IA com o campo de raio 24, cartões do Meet de raio 12.
# Cada palco tem uma janela pequena do Kite (.mini, 720 x 450) e o elemento principal em foco (.focus).
# O cartoes.js aproxima a janela no elemento, clica, e troca a janela pelo elemento grande no centro.
import html

def build(icon, filled, k):
    i = 0 if k == 'en' else 1
    L = lambda en, pt: html.escape((en, pt)[i], quote=False)
    I = lambda n, cls='': icon(n).replace('<svg ', f'<svg class="i {cls}" ', 1)
    F = lambda n, cls='': filled(n).replace('<svg class="fill" ', f'<svg class="i fill {cls}" ', 1)
    CUR = '<svg class="cur" viewBox="0 0 24 32" aria-hidden="true"><path d="M3.5 2.5v22.2l5.3-5.1 3.6 8.4 3.9-1.7-3.6-8.2h7.4z"/></svg>'
    TIP = '<span class="tip"></span>'
    words = lambda s: ''.join(f'<span class="w">{w} </span>' for w in s.split())

    def addr(host, lock=True):
        lk = (f'<span class="lock ib28" data-hover><span class="sw on">{F("lock")}</span><span class="sw alt">{I("info-circle")}</span></span>'
              if lock else f'<span class="ib28">{I("eye-off")}</span>')
        return f'<div class="addr">{lk}<span class="host">{host}</span><span class="ib28">{I("star")}</span><span class="ib28">{I("moon")}</span></div>'

    def topbar(host, right='', lock=True):
        return (f'<div class="kbar"><span class="ib">{I("chevron-left")}</span><span class="ib">{I("chevron-right")}</span>'
                f'<span class="ib">{I("refresh")}</span>{addr(host, lock)}{right}</div>')

    def side(tabs, on=1, title='Personal', vault='', cls=''):
        rows = ''.join(f'<div class="stab{" on" if n == on else ""}"><i style="background:{c}"></i><span>{t}</span></div>' for n, (t, c) in enumerate(tabs))
        return (f'<div class="mside {cls}"><div class="tl"><i></i><i></i><i></i></div>{vault}<div class="prof">{title}</div>{rows}'
                f'<div class="stab new">{I("plus")}<span>{L("New Tab", "Nova Aba")}</span></div></div>')

    TABS = [('Mail', '#3b82f6'), ('apple.com', '#1d1d1f'), ('Calendar', '#ef4444'), ('Docs', '#2563eb'), ('Figma', '#a855f7')]

    def page(extra=''):
        return (f'<div class="kpage"><div class="pz"><div class="pnav"><i></i><i></i><i></i><i></i><i></i><i></i></div>'
                f'<div class="phero"><b></b><em></em><em class="s"></em><span></span></div>'
                f'<div class="pgrid"><i></i><i></i><i></i></div></div>{extra}</div>')

    def mini(inner, cls=''):
        return f'<div class="mini kwin {cls}">{inner}</div>'

    def switch(on, name=''):
        return f'<span class="ksw{" on" if on else ""}" data-sw="{name}"><i></i></span>'

    def row(ic, title, trail, name=''):
        return f'<div class="krow" data-row="{name}"><span class="ri">{I(ic)}</span><span class="rt">{title}</span>{trail}</div>'

    def drop(v):
        return f'<span class="kdrop">{v}{I("chevron-down")}</span>'

    S = {}

    # 01 Opções do site: a janela, o cadeado em zoom, e o menu completo em foco.
    ask = L('Ask', 'Perguntar')
    menu = (f'<div class="kmenu">'
            f'<div class="mh"><span class="fav">{I("world")}</span><span><b>apple.com</b><small>{F("lock")}{L("Secure Connection", "Conexão Segura")}</small></span></div><hr>'
            + row('search', 'Zoom', f'<span class="zoom"><span class="ib" data-z="-">{I("minus")}</span><span class="zv">100%</span><span class="ib" data-z="+">{I("plus")}</span></span>')
            + '<hr>' + row('moon', L('Dark Mode', 'Modo Escuro'), switch(False, 'dark'), 'dark')
            + row('hand-stop', L('Block Ads', 'Bloquear Anúncios'), switch(True, 'ads'))
            + row('braces', 'JavaScript', switch(True, 'js')) + '<hr>'
            + row('bell', L('Notifications', 'Notificações'), drop(ask))
            + row('video', L('Camera', 'Câmera'), drop(ask))
            + row('microphone', L('Microphone', 'Microfone'), drop(ask))
            + row('click', L('AI Clicks Without Asking', 'IA Clica Sem Perguntar'), switch(False, 'ai')) + '<hr>'
            + row('app-window', L('Sidebar Counter', 'Contador na Barra Lateral'), switch(True))
            + row('shield', L('Protect From Hibernation', 'Proteger da Hibernação'), switch(False, 'prot'), 'prot')
            + row('picture-in-picture', L('Picture in Picture', 'Imagem Sobre Imagem'), '') + '</div>')
    S['opcoes'] = (mini(side(TABS) + f'<div class="mmain">{topbar("apple.com")}{page()}</div>')
                   + f'<div class="focus">{menu}</div>{TIP}{CUR}')

    # 02 Mídia: um site de vídeo, a pílula em zoom, e o player grande.
    wave = '<span class="wave"><i></i><i></i><i></i><i></i><i></i></span>'
    pill = f'<span class="mpill"><span class="cover vid"></span>{wave}</span>'
    vsite = (f'<div class="kpage vsite"><div class="vtop"><span class="vlogo">{F("player-play")}</span><b>Video</b><span class="vsearch"></span></div>'
             f'<div class="vmain"><div class="vplayer"><span class="vbar"><i></i></span></div><div class="vlist"><i></i><i></i><i></i><i></i></div></div>'
             f'<div class="vtitle"></div><div class="vtitle s"></div></div>')
    island = (f'<div class="island"><div class="ih"><span class="cover big vid"></span><span class="meta"><b class="tt">{L("Building a Browser in Swift", "Criando um Navegador em Swift")}</b>'
              f'<small class="ar">Kite Lab · {L("Episode 4", "Episódio 4")}</small><small class="src">{I("player-play")}video.example</small></span>'
              f'{wave.replace("wave", "wave big")}<span class="ib x">{I("x")}</span></div>'
              f'<div class="prog"><span class="pt"><i></i></span><span class="tm"><span class="t0">4:12</span><span class="t1">-8:31</span></span></div>'
              f'<div class="ctl"><span class="ib" data-k="prev">{F("player-skip-back")}</span>'
              f'<span class="play"><span class="sw on">{F("player-pause")}</span><span class="sw">{F("player-play")}</span></span>'
              f'<span class="ib" data-k="next">{F("player-skip-forward")}</span><span class="ib pip" data-k="pip">{I("picture-in-picture")}</span></div></div>')
    S['player'] = (mini(side(TABS[:3] + [('video.example', '#e5484d')], 3) + f'<div class="mmain">{topbar("video.example", pill)}{vsite}</div>')
                   + f'<div class="focus">{island}</div>{TIP}{CUR}')

    # 03 IA: o botão da IA na barra do topo, e o painel em foco resumindo a página.
    acts = ''.join(f'<div class="qa" data-qa="{n}"><span class="ri">{I(ic)}</span>{t}</div>' for n, (ic, t) in enumerate([
        ('file-text', L('Summarize Page', 'Resumir a Página')), ('language', L('Translate Page', 'Traduzir a Página')),
        ('list-check', L('List the Key Points', 'Listar os Pontos Principais'))]))
    answer = [L('Page Summary', 'Resumo da Página'),
              L('Holiday gifts lead the page, with a new lineup for every budget.', 'Presentes de fim de ano abrem a página, com opções para todo orçamento.'),
              L('iPhone, Watch and AirPods each get a short highlight.', 'iPhone, Watch e AirPods ganham um destaque curto cada.'),
              L('Delivery and pickup dates close the page.', 'Datas de entrega e retirada fecham a página.')]
    msg = (f'<div class="bubble">{L("Summarize this page", "Resuma esta página")}</div>'
           f'<div class="ans"><div class="who"><span class="logo">{F("sparkles")}</span>Claude</div>'
           f'<div class="think">{I("bulb")}<span>{L("Thinking…", "Pensando…")}</span></div>'
           f'<h4>{words(answer[0])}</h4><ul>' + ''.join(f'<li>{words(a)}</li>' for a in answer[1:]) + '</ul>'
           f'<div class="acts"><span class="ib copy"><span class="sw on">{I("copy")}</span><span class="sw ok">{I("check")}</span></span>'
           f'<span class="ib">{I("arrow-back-up")}</span><span class="ib">{I("refresh")}</span></div></div>')
    panel = (f'<div class="kwin side fpanel"><div class="ph"><span class="ib">{I("layout-sidebar-right")}</span><span class="prov">'
             f'<span class="logo">{F("sparkles")}</span>Claude{I("chevron-down")}</span><span class="sp"></span>'
             f'<span class="ib">{I("history")}</span><span class="ib">{I("edit")}</span><span class="av">V</span></div>'
             f'<div class="body"><div class="quick">{acts}</div><div class="msgs">{msg}</div></div>'
             f'<div class="comp"><div class="chipp"><span class="fav">{I("world")}</span><span><b>Apple</b><small>www.apple.com</small></span>{I("x")}</div>'
             f'<div class="ph2">{L("Ask anything", "Pergunte algo")}</div><div class="cb"><span class="ib">{I("paperclip")}</span>'
             f'<span class="sp"></span><span class="ib">{I("microphone")}</span><span class="send">{I("arrow-up")}</span></div></div>'
             f'<div class="foot"><span>{L("Opus · Medium", "Opus · Médio")}{I("chevron-down")}</span></div></div>')
    aibtn = f'<span class="ib" data-ai>{F("sparkles")}</span>'
    S['ia'] = (mini(side(TABS) + f'<div class="mmain">{topbar("apple.com", aibtn)}{page()}</div>')
               + f'<div class="focus">{panel}</div>{TIP}{CUR}')

    # 04 Notas do Meet: a reunião aberta, o botão das notas, e o painel em foco com as falas chegando.
    people = [('AS', 'Ana Souza', 'g', L("Morning, everyone. Let's start with the launch plan.", 'Bom dia, pessoal. Vamos começar pelo plano do lançamento.')),
              ('BB', 'Bruno B.', 'b', L('I finished the sign-in PR and sent it for review.', 'Terminei o PR do login e mandei para revisão.')),
              ('C', 'Carla', 'p', L('I will review it this afternoon.', 'Eu reviso hoje à tarde.')),
              ('AS', 'Ana Souza', 'g', L('Great. Launch stays on Thursday then.', 'Ótimo. O lançamento fica para quinta, então.'))]
    feed = ''.join(f'<div class="mrow {c}"><span class="mav">{a}</span><div><div class="mt"><b>{n}</b><span class="sp"></span>'
                   f'<span class="live">{I("wave-sine")}</span><span class="tm">10:0{2 + j}:{14 + j * 9}</span></div>'
                   f'<p>{words(t)}</p></div></div>' for j, (a, n, c, t) in enumerate(people))
    notes = (f'<div class="notes"><h4>{L("Decisions", "Decisões")}</h4><ul><li>{L("Launch stays on Thursday", "Lançamento fica para quinta")}</li></ul>'
             f'<h4>{L("Tasks", "Tarefas")}</h4><ul><li>{L("Carla reviews the sign-in PR", "Carla revisa o PR do login")}</li>'
             f'<li>{L("Ana shares the launch checklist", "Ana manda o checklist do lançamento")}</li></ul></div>')
    mpanel = (f'<div class="kwin side meetw fpanel"><div class="ph"><span class="rec"></span><b class="mtitle">Sprint Planning</b><span class="sp"></span>'
              f'<span class="ib">{F("player-pause")}</span><span class="ib">{I("x")}</span></div>'
              f'<div class="mbar"><span class="seg"><i class="knob"></i><span data-seg="0" class="on">Feed</span><span data-seg="1">{L("Notes", "Notas")}</span></span>'
              f'<span class="sp"></span><span class="kdrop">{L("Language", "Idioma")}{I("chevron-down")}</span></div>'
              f'<div class="mbody"><div class="feed">{feed}</div>{notes}</div>'
              f'<div class="mact"><span class="kbtn">{I("device-floppy")}{L("Save Notes", "Salvar Notas")}</span>'
              f'<span class="kbtn">{L("Summarize", "Resumir")}{I("chevron-down")}</span></div></div>')
    tiles = ''.join(f'<i class="t{n}"><b>{a}</b></i>' for n, a in enumerate(['AS', 'BB', 'C', 'V']))
    meetpage = f'<div class="kpage meetp"><div class="tiles">{tiles}</div><div class="mctl"><i></i><i></i><i class="end"></i><i></i></div></div>'
    notesbtn = f'<span class="ib" data-notes>{I("notes")}<i class="dot"></i></span>'
    S['meet'] = (mini(side(TABS[:3] + [('Meet', '#16a34a')], 3) + f'<div class="mmain">{topbar("meet.example", notesbtn)}{meetpage}</div>')
                 + f'<div class="focus">{mpanel}</div>{TIP}{CUR}')

    # 05 Janela privada: o cadeado da barra, e a tela de bloqueio grande.
    ptabs = [('Bank', '#64748b'), (L('Health Portal', 'Portal de Saúde'), '#0ea5e9'), (L('Gift Ideas', 'Ideias de Presente'), '#f59e0b')]
    vault = f'<div class="pvault">{I("lock")}{L("Private", "Privada")}</div>'
    lockcard = (f'<div class="lockcard"><span class="lk"><span class="sw on">{F("lock")}</span><span class="sw">{I("lock-open")}</span></span>'
                f'<b>{L("Private Windows Locked", "Janelas Privadas Bloqueadas")}</b><small>{L("They show with Touch ID", "Aparecem com o Touch ID")}</small>'
                f'<span class="ubtn">{I("fingerprint")}{L("Unlock", "Desbloquear")}</span></div>')
    tipl = L('Lock Private Windows', 'Bloquear Janelas Privadas')
    lockbtn = f'<span class="ib lockb" data-tip="{tipl}">{I("lock")}</span>'
    S['privada'] = (mini(side(ptabs, 1, L('Private Window', 'Janela Privada'), vault, 'pv')
                         + f'<div class="mmain">{topbar("portal.example", lockbtn, lock=False)}{page()}</div>', 'priv')
                    + f'<div class="focus">{lockcard}</div>{TIP}{CUR}')

    # 06 Memória: Ajustes aberto sobre a janela, a seção Memória em zoom e depois grande.
    def memsec(cls=''):
        return (f'<div class="kwin set {cls}"><div class="sh">{L("Memory", "Memória")}</div><div class="box">'
                f'<div class="srow"><span>{L("Kite Now", "Kite Agora")}</span><span class="v"><b class="n" data-n="mem">1.42 GB</b> {L("of 6 GB", "de 6 GB")}</span></div>'
                f'<div class="mbarw"><i></i></div>'
                f'<div class="srow"><span>{L("Pages, Network and Graphics", "Páginas, Rede e Imagem")}</span><span class="v"><b class="n" data-n="web">980 MB</b></span></div>'
                f'<div class="srow"><span>{L("Loaded Tabs", "Abas Carregadas")}</span><span class="v"><b class="n" data-n="tabs">8</b> {L("of 33", "de 33")}'
                f'<span class="hib"> · <b class="n" data-n="hib">2</b> {L("hibernated today", "hibernadas hoje")}</span></span></div>'
                f'<div class="srow sbtn"><span class="mbtn">{L("Free Up Memory", "Liberar Memória")}</span></div></div>'
                f'<div class="sh">{L("Features", "Recursos")}</div><div class="box">'
                + ''.join(f'<div class="frow"><span class="fi">{I(ic)}</span><span><b>{t}</b><small>{d}</small></span>{switch(on)}</div>' for ic, t, d, on in [
                    ('gauge', L('Memory Limit', 'Limite de Memória'), L('Hibernates idle tabs when Kite goes over the limit', 'Hiberna abas paradas quando o Kite passa do limite'), True),
                    ('layers-subtract', L('Background Tabs', 'Abas em Segundo Plano'), L('A tab opened with ⌘ loads in the background', 'Aba aberta com ⌘ carrega em segundo plano'), False)])
                + '</div></div>')
    groups = ''.join(f'<div class="sg{" on" if n == 0 else ""}">{I(ic)}<span>{t}</span></div>' for n, (ic, t) in enumerate([
        ('cpu', L('Memory', 'Memória')), ('world', L('Navigation', 'Navegação')), ('sparkles', 'IA' if i else 'AI'),
        ('lock', L('Privacy', 'Privacidade')), ('player-play', L('Media', 'Mídia'))]))
    settings = f'<div class="setwin"><div class="sside"><div class="tl"><i></i><i></i><i></i></div>{groups}</div><div class="smain">{memsec("inmini")}</div></div>'
    S['memoria'] = (mini(side(TABS) + f'<div class="mmain">{topbar("apple.com")}{page()}</div>{settings}')
                    + f'<div class="focus">{memsec("fset")}</div>{TIP}{CUR}')
    return S
