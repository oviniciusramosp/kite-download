# O filme do Savanna: as mesmas janelas dos argumentos do site (tools/cenas.py + cenas/cenas.css + cenas/motor.js), num
# palco de 1920 x 1080 com câmera. Este arquivo escreve a página, o filme.js anima e o gravar.js fotografa cada quadro.
# Uso: python3 filme.py <en|pt> <pasta de saída>
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))
sys.path[:0] = [os.path.join(AQUI, '..')]
import cenas as C
k, saida = sys.argv[1], sys.argv[2]
E, P, L = C.E, 'file://' + RAIZ + '/', (lambda en, pt: pt if k == 'pt' else en)
t = C.textos(k)

# Os perfis da faixa (ProfileDock), com os símbolos dos avatares desenhados na forma do SF Symbols.
S = {
    'house': 'M12 2.6c.5 0 .95.18 1.33.5l8.9 7.6c.5.43.35 1.2-.33 1.2h-1.7v7.3c0 1.2-.9 2.1-2.1 2.1h-3.6v-6.1c0-.5-.35-.85-.85-.85h-3.3c-.5 0-.85.35-.85.85v6.1H5.9c-1.2 0-2.1-.9-2.1-2.1v-7.3H2.1c-.68 0-.83-.77-.33-1.2l8.9-7.6c.38-.32.83-.5 1.33-.5Z',
    'briefcase': 'M9.4 3.2h5.2c1.35 0 2.2.85 2.2 2.2v1.1h2.7c1.7 0 2.7 1 2.7 2.7v2.5c-3 1.25-6.4 1.95-10.2 1.95S4.8 12.95 1.8 11.7V9.2c0-1.7 1-2.7 2.7-2.7h2.7V5.4c0-1.35.85-2.2 2.2-2.2Zm.2 1.8c-.35 0-.6.25-.6.6v.9h6v-.9c0-.35-.25-.6-.6-.6H9.6ZM1.8 13.5c3.1 1.15 6.5 1.8 10.2 1.8s7.1-.65 10.2-1.8v4.8c0 1.7-1 2.7-2.7 2.7h-15c-1.7 0-2.7-1-2.7-2.7v-4.8Z',
    'graduationcap': 'M11.1 4.35a2 2 0 0 1 1.8 0l9.9 5c.75.4.75 1.4 0 1.8l-9.9 5a2 2 0 0 1-1.8 0L2.6 11.9v5.3a.8.8 0 0 1-1.6 0v-6.4c0-.6.1-1.1.6-1.4l9.5-5.05ZM5.4 15.1l5 2.55a3.5 3.5 0 0 0 3.2 0l5-2.55v2.4c0 .5-.2.85-.6 1.1-1.75 1.1-3.75 1.7-6 1.7s-4.25-.6-6-1.7c-.4-.25-.6-.6-.6-1.1v-2.4Z',
    'airplane': 'M22.2 12c0-1.05-1.45-1.8-3.1-1.8h-4.3L9.3 3.1c-.2-.25-.45-.4-.75-.4H7.2c-.4 0-.6.35-.45.75l2.6 6.75H5.2L3.3 7.9c-.15-.2-.35-.3-.6-.3h-.6c-.35 0-.55.25-.45.6L2.8 12l-1.15 3.8c-.1.35.1.6.45.6h.6c.25 0 .45-.1.6-.3l1.9-2.3h4.15l-2.6 6.75c-.15.4.05.75.45.75h1.35c.3 0 .55-.15.75-.4l5.5-7.1h4.3c1.65 0 3.1-.75 3.1-1.8Z',
    'heart': 'M12 21.1c-.3 0-.6-.15-.9-.35C5.2 16.9 1.9 12.9 1.9 8.8c0-3.4 2.35-5.8 5.4-5.8 1.95 0 3.6 1 4.7 2.75C13.1 4 14.75 3 16.7 3c3.05 0 5.4 2.4 5.4 5.8 0 4.1-3.3 8.1-9.2 11.95-.3.2-.6.35-.9.35Z',
}
PERFIS = [('house', '#4f82ee', t['personal']), ('briefcase', '#ec8a3c', t['work']), ('graduationcap', '#8a5cd0', L('Studies', 'Estudos')),
          ('airplane', '#2ba37a', L('Travel', 'Viagens')), ('heart', '#e5577f', L('Family', 'Família'))]
faixa = '<div class="faixa">' + ''.join(
    f'<div class="pf" style="--c:{c}"><svg viewBox="0 0 24 24"><path fill-rule="evenodd" d="{S[s]}"/></svg></div>' for s, c, _ in PERFIS) \
    + f'<div class="pf mais">{C.sf("plus", 14)}</div><i class="atual"></i>' \
    + ''.join(f'<span class="dica">{E(n)}</span>' for _, _, n in PERFIS) + f'<span class="dica">{L("New Profile", "Novo Perfil")}</span></div>'

# Nas outras janelas, os mesmos perfis em repouso.
velho = C.sidebar
def sidebar(p, t_, perfil, itens, cls='', id_=''):
    import re
    at = 1 if perfil == t['work'] else 0  # a janela da abertura tem a faixa de verdade no lugar
    d = ''.join(f'<i class="{"a" if n == at else ""}" style="--d:{c}"></i>' for n, c in enumerate([c for _, c, _ in PERFIS] + ['rgba(0,0,0,.16)']))
    return re.sub(r'<div class="dots">.*?</div>', f'<div class="dots">{d}</div>', velho(p, t_, perfil, itens, cls, id_))
C.sidebar = sidebar


def figura(nome, jan, w, h, passos='[]'):
    return (f'<figure class="sv" data-cena="{nome}" data-roteiro=\'{{"passos":{passos}}}\' style="--cw:{w};--ch:{h};width:{w}px;height:{h}px">'
            f'<div class="sv-in" style="width:{w}px;height:{h}px"><div class="camv">{jan}</div>{C.CUR}</div></figure>')


def cena(nome, w, h):
    return C.cena(nome, k, P, botao=False, tam=(w, h)).replace('aspect-ratio:', f'width:{w}px;height:{h}px;aspect-ratio:', 1)


def abertura():
    """A janela da abertura, num plano só: do perfil Estudos para o Pessoal, pela faixa, e do Pessoal para o Trabalho, pelo
    link da mensagem. Os três perfis ficam lado a lado, como no ProfileSwipe."""
    est = C.sidebar(P, t, L('Studies', 'Estudos'), [('sec', t['pinned']), ('tab', 'gmail', 'Inbox', 0, {}), ('tab', 'calendar', 'Calendar', 0, {}), ('tab', 'notion', 'Notion', 0, {}),
        ('sec', t['groups']), ('pasta', L('Product Design', 'Design de Produto'), 2, 0), ('tab', 'apple', 'Apple', 1, {'sel': True}), ('tab', 'medium', 'Medium', 1, {}),
        ('pasta', t['reading'], 2, 0), ('tab', 'verge', 'The Verge', 1, {}), ('tab', 'wikipedia', 'Wikipedia', 1, {}), ('gap',),
        ('tab', 'youtube', 'YouTube', 0, {})], 'p3', ' style="--tint:#8a5cd0"')
    pes = C.sidebar(P, t, t['personal'], [('sec', t['pinned']), ('tab', 'gmail', 'Inbox', 0, {}), ('tab', 'calendar', 'Calendar', 0, {}), ('tab', 'whatsapp', 'WhatsApp', 0, {'sel': True}),
        ('sec', t['groups']), ('pasta', t['trip'], 2, 0), ('tab', 'booking', t['hotels'], 1, {}), ('tab', 'maps', 'Google Maps', 1, {}),
        ('pasta', t['rest'], 2, 0), ('tab', 'timeout', 'Time Out Lisbon', 1, {}), ('tab', 'tripadvisor', 'Tripadvisor', 1, {}), ('gap',),
        ('tab', 'nyt', 'The New York Times', 0, {})], 'p1', ' style="--tint:#4f82ee"')
    tra = C.sidebar(P, t, t['work'], [('sec', t['pinned']), ('tab', 'gmail', 'Inbox', 0, {}), ('tab', 'notion', 'Notion', 0, {}), ('tab', 'calendar', 'Calendar', 0, {}),
        ('sec', t['groups']), ('pasta', 'Sprint', 2, 0), ('tab', 'github', 'GitHub', 1, {}), ('tab', 'meet', 'Google Meet', 1, {}), ('gap',),
        ('tab', 'docs', t['doc'] + ' - Google Docs', 0, {'sel': True, 'out': True, 'data': {'on': '!aba:out'}})], 'p2', ' style="--tint:#ec8a3c"')
    lat = f'<div class="sbs">{est}{pes}{tra}<div class="lights"><i></i><i></i><i></i></div>{faixa}</div>'
    jan = C.janela('pessoal prof', '#8a5cd0', lat, ('www.apple.com', 'pessoal', 'web.whatsapp.com'),
                   C.whatsapp(P, t) + C.apple(P) + C.docs(P, t), '', 1440, 900, on='pessoal:pes trabalho:trab')
    velha = '<span class="url" data-quando="pessoal">web.whatsapp.com</span>'
    assert velha in jan
    jan = jan.replace(velha, velha.replace('"pessoal"', '"pessoal !trabalho"') + '<span class="url" data-quando="trabalho">docs.google.com</span>')
    return figura('abertura', jan, 1440, 900)


def tit(id_, *linhas, cls=''):
    return f'<h2 class="tit {cls}" id="{id_}">' + ''.join('<span class="ln">' + ' '.join(f'<span class="pl">{E(p)}</span>' for p in l.split()) + '</span>' for l in linhas) + '</h2>'


ASKS = [('Create a Work profile and a Personal one', 'Crie um perfil Trabalho e um Pessoal'), ('Bring my Chrome bookmarks into Work', 'Traga os favoritos do Chrome para o Trabalho'),
        ('Turn off everything I don’t use', 'Desligue tudo que eu não uso')]
PRONTO = ('Done. Two profiles, your Chrome bookmarks in Work and 9 features turned off.', 'Pronto. Dois perfis, os favoritos do Chrome no Trabalho e 9 recursos desligados.')
baloes = ''.join(f'<p class="bubble">{E(L(*a))}</p>' for a in ASKS) + f'<p class="bubble reply">{E(L(*PRONTO))}</p>'

ATOS = {
    'marca': f'<img class="icone" src="{P}tools/icone/macos-claro.png">' + tit('t-marca', *L(('The Mac Browser', 'for People Who Live With AI'), ('O Navegador de Mac', 'para Quem Vive com IA')), cls='g'),
    'abertura': tit('t-links', L('Links Open Where They Belong', 'Links Abrem Onde Devem'), cls='topo') + abertura(),
    'ia': tit('t-ia', *L(('An AI That Sees', 'the Page You’re On'), ('Uma IA que Vê a Página', 'em que Você Está')), cls='g') + cena('ai', 1440, 900),
    'pedido': tit('t-pedido', *L(('Set Up', 'by Asking'), ('Configurado', 'com um Pedido')), cls='lado') + f'<div class="conversa">{baloes}</div>',
    'memoria': tit('t-memoria', *L(('Idle Tabs Hand', 'Their Memory to Your AI'), ('Aba Parada Devolve', 'a Memória para a Sua IA')), cls='g') + cena('memory', 1440, 900),
    'meet': tit('t-meet', L('Meet Notes With No Bot in the Call', 'Notas do Meet sem Robô na Reunião'), cls='topo') + cena('meet', 1360, 640).replace('--tint:#4f82ee', '--tint:#ec8a3c'),
    'trio': tit('t-later', L('Read Later', 'Ler Depois'), cls='topo') + tit('t-ads', L('Ads Blocked', 'Anúncios Bloqueados'), cls='topo') + tit('t-lock', L('Private Windows Locked', 'Janelas Privadas Trancadas'), cls='topo')
            + cena('later', 864, 580) + cena('ads', 760, 522) + cena('lock', 760, 522),
    'motor': f'<img class="outro" id="chrome" src="{P}apps/chrome.png"><img class="outro" id="safari" src="{P}apps/safari.png">' + tit('t-motor', *L(('Chrome’s Habits', 'on Safari’s Engine'), ('Os Hábitos do Chrome', 'no Motor do Safari')), cls='g'),
    'fim': f'<img class="icone" src="{P}tools/icone/macos-claro.png">' + tit('t-nome', 'Savanna', cls='g') + tit('t-fim', L('Free in Beta', 'Grátis no Beta'), cls='sub') + tit('t-url', 'savannabrowser.com', cls='url'),
}
pag = f'''<!DOCTYPE html><html lang="{'en' if k == 'en' else 'pt-BR'}"><head><meta charset="utf-8"><title>filme</title>
<link rel="stylesheet" href="{P}cenas/cenas.css"><link rel="stylesheet" href="{P}tools/filme/filme.css"></head>
<body><div id="palco"><div id="fundo"><i id="g1"></i><i id="g2"></i></div>{''.join(f'<section class="ato" id="{n}">{h}</section>' for n, h in ATOS.items())}</div>
<script src="{P}tools/filme/relogio.js"></script><script src="{P}cenas/motor.js"></script><script src="{P}tools/filme/filme.js"></script></body></html>'''
os.makedirs(saida, exist_ok=True)
open(os.path.join(saida, f'filme.{k}.html'), 'w').write(pag)
