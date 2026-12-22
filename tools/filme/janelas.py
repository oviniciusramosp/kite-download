# As janelas do Savanna que aparecem no filme, com as peças do site (tools/cenas.py), um para um com o app.
# As páginas de dentro (o restaurante e o site em construção) são inventadas para o filme.
# Uso: python3 janelas.py <en|pt>   (escreve o JSON na saída)
import json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..'))
import cenas
from cenas import E, sf
k = sys.argv[1]; pt = k == 'pt'; P = '../../'
L = lambda en, p: p if pt else en
t = cenas.textos(k); claude = cenas.claude_logo()
AZUL = cenas.TINT['personal']; LARANJA = cenas.TINT['work']

def tabler(n, tam=16):
    s = open(os.path.join(AQUI, 'node_modules/@tabler/icons/icons/outline', n + '.svg')).read()
    c = re.sub(r'^.*?<svg[^>]*>|</svg>\s*$', '', s, flags=re.S)
    return f'<svg class="tb" viewBox="0 0 24 24" style="width:{tam}px;height:{tam}px">{c}</svg>'

def painel(chip, pasta, modelo, conversa):
    """O painel de IA (AIPanelView), vazio, com a conversa que o filme preenche."""
    ch = f'<div class="chip"><span class="pl">{chip[0]}</span><span class="ct"><b>{E(chip[1])}</b><small>{E(chip[2])}</small></span>{sf("xmark", 12, "cx")}</div>' if chip else ''
    return (f'<div class="spanel ai"><div class="sh">{sf("sidebar.right", 14, "first")}<span class="prov">{claude}<b>Claude</b>{sf("chevron.down", 10)}</span>'
            f'<span class="sp"></span><span class="ib">{sf("clock.arrow.circlepath", 14)}</span><span class="ib">{sf("square.and.pencil", 14)}</span><span class="av">V</span></div>'
            f'<div class="chat">{conversa}</div>'
            f'<div class="composer">{ch}<div class="in"><span class="ph">{E(t["ask"])}</span><span class="typed"></span><i class="caret"></i></div>'
            f'<div class="tools">{sf("paperclip", 14)}{sf("text.bubble", 14)}<span class="sp"></span>{sf("mic", 14)}<span class="send">{sf("arrow.up", 13)}</span></div></div>'
            f'<div class="foot"><span>{sf("folder.fill", 13)}{E(pasta)}{sf("chevron.down", 9)}</span><span>{E(modelo)}{sf("chevron.down", 9)}</span></div></div>')

quem = f'<div class="who">{claude}<b>Claude</b></div>'

# ---- 1. Reserva num restaurante: a IA age na página ----
dias = L(['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'], ['Seg', 'Ter', 'Qua', 'Qui', 'Sex', 'Sáb', 'Dom'])
horas = L(['6:30 PM', '7:00 PM', '7:30 PM', '8:00 PM', '8:30 PM', '9:00 PM'], ['18:30', '19:00', '19:30', '20:00', '20:30', '21:00'])
rest = (f'<div class="rest"><header><b>Casa do Rio</b><nav><span>{L("Menu", "Cardápio")}</span><span>{L("The House", "A Casa")}</span><span>{L("Book", "Reservas")}</span></nav></header>'
        f'<h1>{L("Dinner by the river.", "Jantar à beira do rio.")}</h1>'
        f'<div class="ficha"><div class="lado"><h6>{L("Guests", "Pessoas")}</h6><div class="op gente">' + ''.join(f'<i>{n}</i>' for n in range(1, 7)) + '</div>'
        f'<h6>{L("Day", "Dia")}</h6><div class="op dias">' + ''.join(f'<i><small>{d}</small>{n}</i>' for d, n in zip(dias, range(12, 19))) + '</div>'
        f'<h6>{L("Time", "Horário")}</h6><div class="op horas">' + ''.join(f'<i>{h}</i>' for h in horas) + '</div></div>'
        f'<div class="lado"><h6>{L("Name", "Nome")}</h6><div class="campo nm"><span></span></div><h6>{L("Email", "E-mail")}</h6><div class="campo em"><span></span></div>'
        f'<div class="total"><span class="res"></span></div><div class="reservar">{L("Reserve", "Reservar")}</div></div></div>'
        f'<div class="feito"><svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="29"/><path d="M20 33.5l8.5 8.5L45 24.5"/></svg>'
        f'<h1>{L("See you Friday.", "Até sexta.")}</h1><p>{L("Table for 4 · Friday, 16 · 8:00 PM", "Mesa para 4 · Sexta, 16 · 20:00")}</p></div></div>')
lateral = cenas.sidebar(P, t, t['personal'], [i if i[0] != 'tab' or i[1] not in ('apple',) else ('tab', 'timeout', 'Casa do Rio', 0, {'sel': True}) for i in cenas.sidebar_pessoal(t)])
pedido = L('Book a table for 4 this Friday at 8', 'Reserve uma mesa para 4 na sexta às 8')
conv = (f'<p class="ububble">{E(pedido)}</p><div class="ans">{quem}<div class="passo">{tabler("click", 16)}<span></span></div>'
        f'<p class="fim">{L("Booked for 4, Friday at 8:00 PM.", "Reservado para 4, sexta às 20:00.")}</p></div>')
modal = (f'<div class="veu"><div class="okm"><span class="oic">{tabler("send", 18)}</span><b>{L("Submit Form", "Enviar Formulário")}</b>'
         f'<p>{L("Claude wants to submit the “Reserve” form on casadorio.pt.", "Claude quer enviar o formulário de “Reservar” em casadorio.pt.")}</p>'
         f'<div class="obs"><span>{L("Cancel", "Cancelar")}</span><span class="ok">{L("Send", "Enviar")}</span></div></div></div>')
fav_c = '<b class="cr">C</b>'
reserva = cenas.janela('pessoal panel-on', AZUL, lateral.replace(cenas.FAV(P, 'timeout') + '<span>Casa', fav_c + '<span>Casa'), 'casadorio.pt', rest,
                       painel((fav_c, 'Casa do Rio', 'casadorio.pt'), t['noproj'], t['model'], conv), 1440, 900, sobre=modal)

# ---- 2. Site em construção: apontar e mudar o código ----
site = (f'<div class="halo"><header><b>halo</b><nav><span>{L("Lamps", "Luminárias")}</span><span>{L("Rooms", "Ambientes")}</span><span>{L("Story", "História")}</span></nav></header>'
        f'<div class="anel"><i></i></div><h1>{L("Light that follows<br>your day.", "Luz que acompanha<br>o seu dia.")}</h1><p>{L("A lamp that wakes up and winds down with you.", "Uma luminária que acorda e descansa com você.")}</p>'
        f'<span class="cta">{L("Pre-order", "Comprar na pré-venda")}</span></div>')
nota = L('Bigger, rounder, and let it glow', 'Maior, redondo e com brilho')
pin = (f'<div class="alvo"><span>span.cta</span></div><b class="pino">1</b><div class="coment"><div class="ch"><b>1</b><span>span.cta</span></div><div class="cc"><span class="ph">{L("Comment", "Comentário")}</span><span class="tx"></span><i class="caret"></i></div>'
       f'<div class="cb"><span>{L("Cancel", "Cancelar")}</span><span class="ok">{L("Add", "Adicionar")}</span></div></div>')
lat2 = cenas.sidebar(P, t, t['work'], [('sec', t['pinned']), ('tab', 'gmail', 'Inbox', 0, {}), ('tab', 'github', 'GitHub', 0, {}), ('tab', 'notion', 'Notion', 0, {}),
                                       ('sec', t['groups']), ('pasta', 'Halo', 2, 0), ('tab', 'docs', L('Launch Plan', 'Plano do Lançamento'), 1, {}), ('tab', 'meet', 'Google Meet', 1, {}), ('gap',),
                                       ('tab', 'news', 'Halo - localhost', 0, {'sel': True})]).replace(cenas.FAV(P, 'news'), '<b class="cr hl">h</b>')
cod = [('.cta {', ''), ('  padding: 10px 14px;', 'm'), ('  border-radius: 4px;', 'm'), ('  background: #3a3a40;', 'm'), ('  padding: 20px 38px;', 'p'), ('  border-radius: 999px;', 'p'),
       ('  background: #ffb454;', 'p'), ('  box-shadow: 0 0 60px #ffb45499;', 'p'), ('}', '')]
conv2 = (f'<p class="ububble"><b class="pn">1</b>{E(nota)}</p><div class="ans">{quem}<div class="passo edit">{tabler("pencil", 16)}<span>{L("Edited", "Editou")} hero.css</span><em>+4</em><s>−3</s></div>'
         f'<pre class="cod">' + ''.join(f'<code class="{c}">{E(x)}</code>' for x, c in cod) + '</pre></div>')
apontar = cenas.janela('trabalho', LARANJA, lat2, 'localhost:3000', site + pin, painel(None, 'halo', t['model'], conv2), 1440, 900)

# ---- 3. Reunião: quem disse o quê, e as suas tarefas ----
t['falas'] = [(n, a, b, c, x) for (n, a, b, c, _), x in zip(t['falas'], [
    L('We launch on March 3. Can you update the plan?', 'O lançamento é em 3 de março. Você atualiza o plano?'),
    L('Sign-in is done. I just need your review.', 'O login está pronto. Só falta a sua revisão.'),
    L('I’ll send you the final copy tonight.', 'Mando o texto final para você hoje à noite.')])]
t['meeting'] = L('Launch Sync', 'Lançamento')
lat3 = cenas.sidebar(P, t, t['work'], [('sec', t['pinned']), ('tab', 'gmail', 'Inbox', 0, {}), ('tab', 'calendar', 'Calendar', 0, {}), ('tab', 'notion', 'Notion', 0, {}),
                                       ('sec', t['groups']), ('pasta', 'Halo', 2, 0), ('tab', 'docs', L('Launch Plan', 'Plano do Lançamento'), 1, {}), ('tab', 'github', 'GitHub', 1, {}), ('gap',),
                                       ('tab', 'meet', 'Meet - ' + t['meeting'], 0, {'sel': True})])
tarefas = L([('Update the launch plan', 'Ana Souza · March 3'), ('Review the sign-in', 'Bruno B.'), ('Read the final copy', 'Carla · Tonight')],
            [('Atualizar o plano do lançamento', 'Ana Souza · 3 de março'), ('Revisar o login', 'Bruno B.'), ('Ler o texto final', 'Carla · Hoje à noite')])
minhas = L('My Tasks', 'Minhas Tarefas')
menu = f'<div class="mres"><span>{L("Meeting Minutes", "Ata da Reunião")}</span><span class="mt">{minhas}</span></div>'
ia3 = (f'<div class="spanel ai sai"><div class="sh">{sf("sidebar.right", 14, "first")}<span class="prov">{claude}<b>Claude</b>{sf("chevron.down", 10)}</span><span class="sp"></span><span class="ib">{sf("square.and.pencil", 14)}</span><span class="av">V</span></div>'
       f'<div class="chat"><div class="ans vis">{quem}<h3>{minhas}</h3>' + ''.join(f'<div class="tar"><i>{sf("circle", 18, "a")}{sf("checkmark.circle.fill", 18, "b")}</i><div><b>{E(a)}</b><small>{E(b)}</small></div></div>' for a, b in tarefas) + '</div></div></div>')
reuniao = cenas.janela('pessoal panel-on', LARANJA, lat3, 'meet.google.com', cenas.meet_pagina(t), cenas.painel_meet(P, t) + menu + ia3, 1440, 900)

json.dump({'win': {'reserva': reserva, 'apontar': apontar, 'reuniao': reuniao}, 'cur': cenas.CUR, 'claude': claude, 'pasta': cenas.pasta(True), 'pedido': pedido, 'nota': nota,
           'horas': horas, 'sf': {n: sf(n, 28) for n in ('sparkles.rectangle.stack', 'touchid', 'hand.raised.fill', 'moon.fill', 'lock.fill', 'captions.bubble', 'cpu')}}, sys.stdout, ensure_ascii=False)
