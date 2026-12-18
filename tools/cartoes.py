# Palcos dos cartões numerados, desenhados em HTML e SVG com as medidas do código do Kite (kite-browser,
# Sources/Kite/UI): barras de 36, botões de ícone de 32 (28 dentro da barra de endereço), menu de 320 com raio 20,
# player de 344 com raio 28, painel da IA com o campo de raio 24, cartões do Meet de raio 12.
# O cartoes.js anima tudo com a Motion: hover de 10%, pressionado de 16%, mola de 0,32 s e cor em 0,24 s.
import html

def build(icon, filled, k):
    i = 0 if k == 'en' else 1
    L = lambda en, pt: html.escape((en, pt)[i], quote=False)
    I = lambda n, cls='': icon(n).replace('<svg ', f'<svg class="i {cls}" ', 1)
    F = lambda n, cls='': filled(n).replace('<svg class="fill" ', f'<svg class="i fill {cls}" ', 1)
    CUR = '<svg class="cur" viewBox="0 0 24 32" aria-hidden="true"><path d="M3.5 2.5v22.2l5.3-5.1 3.6 8.4 3.9-1.7-3.6-8.2h7.4z"/></svg>'
    TIP = '<span class="tip"></span>'

    def topbar(host='apple.com', right=''):
        return (f'<div class="kbar"><span class="ib">{I("chevron-left")}</span><span class="ib">{I("chevron-right")}</span>'
                f'<span class="ib">{I("refresh")}</span><div class="addr"><span class="lock ib28" data-hover>'
                f'<span class="sw on">{F("lock")}</span><span class="sw alt">{I("info-circle")}</span></span>'
                f'<span class="host">{host}</span><span class="ib28">{I("star")}</span><span class="ib28 moon">{I("moon")}</span></div>{right}</div>')

    def page(extra=''):
        return (f'<div class="kpage"><div class="pz"><div class="pnav"><i></i><i></i><i></i><i></i><i></i><i></i></div>'
                f'<div class="phero"><b></b><em></em><em class="s"></em><span></span></div>'
                f'<div class="pgrid"><i></i><i></i><i></i></div></div>{extra}</div>')

    def switch(on, name):
        return f'<span class="ksw{" on" if on else ""}" data-sw="{name}"><i></i></span>'

    def row(ic, title, trail, name=''):
        return f'<div class="krow" data-row="{name}"><span class="ri">{I(ic)}</span><span class="rt">{title}</span>{trail}</div>'

    def drop(v):
        return f'<span class="kdrop">{v}{I("chevron-down")}</span>'

    S = {}

    # 01 Opções do site: o menu que desce do cadeado, com zoom e modo escuro.
    menu = (f'<div class="kmenu">'
            f'<div class="mh"><span class="fav">{I("world")}</span><span><b>apple.com</b><small>{F("lock")}{L("Secure Connection", "Conexão Segura")}</small></span></div><hr>'
            + row('search', 'Zoom', f'<span class="zoom"><span class="ib" data-z="-">{I("minus")}</span><span class="zv">100%</span><span class="ib" data-z="+">{I("plus")}</span></span>')
            + '<hr>' + row('moon', L('Dark Mode', 'Modo Escuro'), switch(False, 'dark'), 'dark')
            + row('hand-stop', L('Block Ads', 'Bloquear Anúncios'), switch(True, 'ads'))
            + row('braces', 'JavaScript', switch(True, 'js')) + '<hr>'
            + row('bell', L('Notifications', 'Notificações'), drop(L('Ask', 'Perguntar')))
            + row('video', L('Camera', 'Câmera'), drop(L('Ask', 'Perguntar')))
            + row('microphone', L('Microphone', 'Microfone'), drop(L('Ask', 'Perguntar'))) + '</div>')
    S['opcoes'] = f'<div class="kwin">{topbar()}{page()}{menu}{TIP}{CUR}</div>'

    # 02 Player: a pílula preta na barra do topo vira o player ao passar o mouse.
    wave = '<span class="wave"><i></i><i></i><i></i><i></i><i></i></span>'
    pill = f'<span class="mpill"><span class="cover c1"></span>{wave}</span>'
    island = (f'<div class="island"><div class="ih"><span class="cover big c1"></span><span class="meta"><b class="tt">Golden Hour</b>'
              f'<small class="ar">Lumen Drive · Night Roads</small><small class="src">{I("music")}radio.example</small></span>'
              f'{wave.replace("wave", "wave big")}<span class="ib x">{I("x")}</span></div>'
              f'<div class="prog"><span class="pt"><i></i></span><span class="tm"><span class="t0">1:14</span><span class="t1">-2:19</span></span></div>'
              f'<div class="ctl"><span class="ib" data-k="prev">{F("player-skip-back")}</span>'
              f'<span class="play"><span class="sw on">{F("player-pause")}</span><span class="sw">{F("player-play")}</span></span>'
              f'<span class="ib" data-k="next">{F("player-skip-forward")}</span></div></div>')
    S['player'] = f'<div class="kwin">{topbar("radio.example", pill)}{page("<div class=albums><i></i><i></i><i></i><i></i></div>")}{island}{TIP}{CUR}</div>'

    # 03 IA: o painel ao lado da página, resumindo o que está aberto.
    acts = ''.join(f'<div class="qa" data-qa="{n}"><span class="ri">{I(ic)}</span>{t}</div>' for n, (ic, t) in enumerate([
        ('file-text', L('Summarize Page', 'Resumir a Página')), ('language', L('Translate Page', 'Traduzir a Página')),
        ('list-check', L('List the Key Points', 'Listar os Pontos Principais'))]))
    answer = [L('Page Summary', 'Resumo da Página'),
              L('Holiday gifts lead the page, with a new lineup for every budget.', 'Presentes de fim de ano abrem a página, com opções para todo orçamento.'),
              L('iPhone, Watch and AirPods each get a short highlight.', 'iPhone, Watch e AirPods ganham um destaque curto cada.'),
              L('Delivery and pickup dates close the page.', 'Datas de entrega e retirada fecham a página.')]
    words = lambda s: ''.join(f'<span class="w">{w} </span>' for w in s.split())
    msg = (f'<div class="bubble">{L("Summarize this page", "Resuma esta página")}</div>'
           f'<div class="ans"><div class="who"><span class="logo">{F("sparkles")}</span>Claude</div>'
           f'<div class="think">{I("bulb")}<span>{L("Thinking…", "Pensando…")}</span></div>'
           f'<h4>{words(answer[0])}</h4><ul>' + ''.join(f'<li>{words(a)}</li>' for a in answer[1:]) + '</ul>'
           f'<div class="acts"><span class="ib copy"><span class="sw on">{I("copy")}</span><span class="sw ok">{I("check")}</span></span>'
           f'<span class="ib">{I("arrow-back-up")}</span><span class="ib">{I("refresh")}</span></div></div>')
    S['ia'] = (f'<div class="kwin side"><div class="ph"><span class="ib">{I("layout-sidebar-right")}</span><span class="prov">'
               f'<span class="logo">{F("sparkles")}</span>Claude{I("chevron-down")}</span><span class="sp"></span>'
               f'<span class="ib">{I("history")}</span><span class="ib">{I("edit")}</span><span class="av">V</span></div>'
               f'<div class="body"><div class="quick">{acts}</div><div class="msgs">{msg}</div></div>'
               f'<div class="comp"><div class="chipp"><span class="fav">{I("world")}</span><span><b>Apple</b><small>www.apple.com</small></span>{I("x")}</div>'
               f'<div class="ph2">{L("Ask anything", "Pergunte algo")}</div><div class="cb"><span class="ib">{I("paperclip")}</span>'
               f'<span class="sp"></span><span class="ib">{I("microphone")}</span><span class="send">{I("arrow-up")}</span></div></div>'
               f'<div class="foot"><span>{L("Opus · Medium", "Opus · Médio")}{I("chevron-down")}</span></div>{CUR}</div>')

    # 04 Notas do Meet: as falas chegam ao vivo, e Notas mostra o que a IA escreveu.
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
    S['meet'] = (f'<div class="kwin side meetw"><div class="ph"><span class="rec"></span><b class="mtitle">Sprint Planning</b><span class="sp"></span>'
                 f'<span class="ib">{F("player-pause")}</span><span class="ib">{I("x")}</span></div>'
                 f'<div class="mbar"><span class="seg"><i class="knob"></i><span data-seg="0" class="on">Feed</span><span data-seg="1">{L("Notes", "Notas")}</span></span>'
                 f'<span class="sp"></span><span class="kdrop">{L("Language", "Idioma")}{I("chevron-down")}</span></div>'
                 f'<div class="mbody"><div class="feed">{feed}</div>{notes}</div>'
                 f'<div class="mact"><span class="kbtn">{I("device-floppy")}{L("Save Notes", "Salvar Notas")}</span>'
                 f'<span class="kbtn">{L("Summarize", "Resumir")}{I("chevron-down")}</span></div>{CUR}</div>')

    # 05 Janela privada: o botão de cadeado cobre a janela e o Touch ID devolve.
    tabs = ''.join(f'<div class="ptab{" on" if n == 1 else ""}"><i></i><span>{t}</span></div>' for n, t in enumerate(
        ['Bank', L('Health Portal', 'Portal de Saúde'), L('Gift Ideas', 'Ideias de Presente')]))
    S['privada'] = (f'<div class="kwin priv"><div class="pside"><div class="tl"><i></i><i></i><i></i></div>'
                    f'<div class="pvault">{I("lock")}{L("Private", "Privada")}</div>{tabs}</div>'
                    f'<div class="pmain"><div class="kbar"><span class="ib">{I("chevron-left")}</span><span class="ib">{I("refresh")}</span>'
                    f'<div class="addr"><span class="ib28">{I("eye-off")}</span><span class="host">portal.example</span></div>'
                    f'<span class="ib lockb" data-tip="{L("Lock Private Windows", "Bloquear Janelas Privadas")}">{I("lock")}</span></div>{page()}</div>'
                    f'<div class="lockscreen"><span class="lk"><span class="sw on">{F("lock")}</span><span class="sw">{I("lock-open")}</span></span>'
                    f'<b>{L("Private Windows Locked", "Janelas Privadas Bloqueadas")}</b><small>{L("They show with Touch ID", "Aparecem com o Touch ID")}</small>'
                    f'<span class="ubtn">{I("fingerprint")}{L("Unlock", "Desbloquear")}</span></div>{TIP}{CUR}</div>')

    # 06 Memória: a seção de Ajustes, com o botão que hiberna as abas de fundo.
    S['memoria'] = (f'<div class="kwin set"><div class="sh">{L("Memory", "Memória")}</div><div class="box">'
                    f'<div class="srow"><span>{L("Kite Now", "Kite Agora")}</span><span class="v"><b class="n" data-n="mem">1.42 GB</b> {L("of 6 GB", "de 6 GB")}</span></div>'
                    f'<div class="mbarw"><i></i></div>'
                    f'<div class="srow"><span>{L("Pages, Network and Graphics", "Páginas, Rede e Imagem")}</span><span class="v"><b class="n" data-n="web">980 MB</b></span></div>'
                    f'<div class="srow"><span>{L("Loaded Tabs", "Abas Carregadas")}</span><span class="v"><b class="n" data-n="tabs">8</b> {L("of 33", "de 33")}'
                    f'<span class="hib"> · <b class="n" data-n="hib">2</b> {L("hibernated today", "hibernadas hoje")}</span></span></div>'
                    f'<div class="srow sbtn"><span class="mbtn">{L("Free Up Memory", "Liberar Memória")}</span></div></div>'
                    f'<div class="sh">{L("Features", "Recursos")}</div><div class="box">'
                    + ''.join(f'<div class="frow"><span class="fi">{I(ic)}</span><span><b>{t}</b><small>{d}</small></span>{switch(on, "")}</div>' for ic, t, d, on in [
                        ('gauge', L('Memory Limit', 'Limite de Memória'), L('Hibernates idle tabs when Kite goes over the limit', 'Hiberna abas paradas quando o Kite passa do limite'), True),
                        ('layers-subtract', L('Background Tabs', 'Abas em Segundo Plano'), L('A tab opened with ⌘ loads in the background', 'Aba aberta com ⌘ carrega em segundo plano'), False)])
                    + f'</div>{CUR}</div>')
    return S
