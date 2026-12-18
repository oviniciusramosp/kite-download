# Gera index.html (en) e pt/index.html do site de download a partir de um modelo só.
# O tour mostra os prints reais do Kite dentro do MacBook (telas/, feitas pelo tools/telas.py), e o demo.js troca e aproxima a câmera.
import re, os, sys, html, json
ICD = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'filme/node_modules/@tabler/icons/icons/')
SITE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')

def paths(n, kind='outline'):
    s = open(ICD + kind + '/' + n + '.svg').read()
    return ''.join(re.findall(r'<path d="([^"]+)"', s))

def icon(n):
    return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="' + paths(n) + '"/></svg>'

def filled(n):
    return '<svg class="fill" viewBox="0 0 24 24" aria-hidden="true"><path d="' + paths(n, 'filled') + '"/></svg>'

DL = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 17v2a2 2 0 0 0 2 2h12a2 2 0 0 0 2 -2v-2M7 11l5 5l5 -5M12 4l0 12"/></svg>'

# Cada cena do tour: ícone, nome, frase curta e os passos. Cada passo é um print da janela (telas/*.webp)
# e, se houver, o ponto onde o cursor clica antes dele aparecer (x e y de 0 a 1 dentro da janela de 1440 x 900).
P = lambda x, y: (round(x / 1440, 4), round(y / 900, 4))
TOUR = [
 ('profiles', 'user-circle', ('Separate Profiles', 'Perfis Separados'),
  ('Each one with its own tabs, logins and color. Switch with one click.', 'Cada um com suas abas, logins e cor. Troque com um clique.'),
  [('01-janela', None), ('02-perfis', P(125, 844)), ('02b-perfis', P(139, 844))]),
 ('ai', 'sparkles', ('AI With Your Own Account', 'IA com a Sua Conta'),
  ('Claude Code and Codex next to the page, with the subscription you already have.', 'Claude Code e Codex ao lado da página, com a assinatura que você já tem.'),
  [('01-janela', None), ('03-ia', P(1411, 26))]),
 ('groups', 'folders', ('Tab Groups', 'Grupos de Abas'),
  ('Folders and subfolders for your tabs, or let the AI sort them for you.', 'Pastas e subpastas para as abas, ou deixe a IA arrumar para você.'),
  [('01-janela', None), ('04-grupos', P(233, 494))]),
 ('memory', 'cpu', ('Light on Memory', 'Leve na Memória'),
  ('Idle tabs hibernate, and what you switch off gives its memory back.', 'Abas paradas hibernam, e o que você desliga devolve a memória.'),
  [('01-janela', None), ('10-memoria', None)]),
 ('meet', 'microphone', ('Meet Notes', 'Notas do Meet'),
  ('Captions and notes from every call, with minutes and tasks written by the AI.', 'Legendas e notas de cada reunião, com ata e tarefas escritas pela IA.'),
  [('01-janela', None), ('11-notas-meet', None)]),
 ('dark', 'moon', ('Dark Mode for Every Site', 'Modo Escuro em Todo Site'),
  ('Even the sites that never had one, set per site.', 'Até nos sites que nunca tiveram, ajustado por site.'),
  [('06-escuro', None)]),
 ('block', 'shield-check', ('Ad and Tracker Blocking', 'Bloqueio de Anúncios'),
  ('Built in with the WebKit blocker, with options for each site.', 'Já vem pronto, com o bloqueador do WebKit e opções para cada site.'),
  [('01-janela', None), ('05-opcoes-do-site', P(582, 26)), ('07-bloqueio', None)]),
 ('music', 'music', ('Music Player', 'Player de Música'),
  ('A pill in the top bar for your tabs, Spotify and Music.', 'Uma pílula na barra do topo para as abas, o Spotify e o Music.'),
  [('01-janela', None), ('08-player-pilula', None), ('08b-player-aberto', P(1111, 26))]),
 ('private', 'fingerprint', ('Touch ID for Private Windows', 'Touch ID nas Janelas Privadas'),
  ('Nothing saved, and locked when you step away.', 'Nada fica salvo, e trancam quando você sai.'),
  [('09-privada', None), ('09b-privada-trancada', None)]),
]
MENU = {'en': ['File', 'Edit', 'View', 'History', 'Profiles', 'Window', 'Help'], 'pt': ['Arquivo', 'Editar', 'Visualizar', 'Histórico', 'Perfis', 'Janela', 'Ajuda']}
CLOCK = {'en': 'Fri Dec 18  9:41 AM', 'pt': 'sex. 18 de dez.  9:41'}

# Cartões numerados do carrossel. Cada um anima, com a Motion, pedaços recortados dos prints reais (pecas/, do tools/pecas.py).
MORE = [
 ('opcoes', ('Options for Each Site', 'Opções de Cada Site'),
  ('Zoom, dark mode, ad blocking and permissions, one click away from the address bar.', 'Zoom, modo escuro, bloqueio e permissões, a um clique da barra de endereço.')),
 ('player', ('Music in the Top Bar', 'Música na Barra do Topo'),
  ('Whatever is playing in a tab turns into a pill. Click it for the full player.', 'O que toca numa aba vira uma pílula. Clique para abrir o player.')),
 ('ia', ('Ask About the Page', 'Pergunte Sobre a Página'),
  ('The AI reads the page you are on and answers right next to it.', 'A IA lê a página aberta e responde bem ao lado dela.')),
 ('meet', ('Meet Notes, Live', 'Notas do Meet ao Vivo'),
  ('Every line of the call lands in the panel while you talk, ready for the minutes.', 'Cada fala da reunião chega ao painel enquanto vocês conversam, pronta para a ata.')),
 ('privada', ('Locked When You Step Away', 'Trancada Quando Você Sai'),
  ('Private windows cover themselves and only come back with Touch ID.', 'As janelas privadas se cobrem e só voltam com o Touch ID.')),
 ('memoria', ('Memory You Can See', 'Memória à Vista'),
  ('See what Kite uses right now and free it with one click.', 'Veja quanto o Kite usa agora e libere com um clique.')),
]
PECAS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pecas', 'tamanhos.json')))

LIGHT = [
 ('cpu', ('Light on Memory', 'Leve na Memória'),
  ('Idle tabs hibernate and give memory back, and a feature you switch off uses nothing at all.', 'Abas paradas hibernam e devolvem a memória, e um recurso desligado não gasta nada.')),
 ('shield-check', ('Ads and Trackers, Blocked', 'Anúncios e Rastreadores Bloqueados'),
  ('The WebKit content blocker, the same as Safari, built in and set per site.', 'O bloqueador do WebKit, o mesmo do Safari, já vem pronto e se ajusta por site.')),
 ('brand-swift', ('Native, Not Chromium', 'Nativo, Sem Chromium'),
  ('Written in Swift with WebKit, the same engine as Safari. No Electron, no hidden copy of Chrome.', 'Feito em Swift com o WebKit, o mesmo motor do Safari. Sem Electron e sem um Chrome escondido.'))
]

FAQ = [
 (('Is Kite free?', 'O Kite é grátis?'),
  ('Yes, Kite is free while it is in beta. Download the zip, move Kite to Applications and open it.', 'Sim, o Kite é grátis enquanto está em beta. Baixe o zip, mova o Kite para Aplicativos e abra.')),
 (('Which Macs does it run on?', 'Em quais Macs ele roda?'),
  ('Macs with Apple silicon on macOS 14 or later. Chrome extensions need macOS 15.4 or later.', 'Macs com Apple silicon no macOS 14 ou mais recente. As extensões do Chrome pedem o macOS 15.4 ou mais recente.')),
 (('Do I need an AI subscription?', 'Preciso de uma assinatura de IA?'),
  ('No. The AI is optional. When you want it, Kite uses Claude Code or Codex already signed in on your Mac, Apple Intelligence or your own API keys.', 'Não. A IA é opcional. Quando você quiser, o Kite usa o Claude Code ou o Codex que já estão no seu Mac, a Apple Intelligence ou as suas chaves de API.')),
 (('Can I bring my bookmarks?', 'Consigo trazer meus favoritos?'),
  ('Yes. Kite imports bookmarks from Safari, Chrome, Arc, Brave, Edge and Vivaldi, into the profile you choose.', 'Sim. O Kite importa os favoritos do Safari, Chrome, Arc, Brave, Edge e Vivaldi, para o perfil que você escolher.')),
 (('Where does my data live?', 'Onde ficam os meus dados?'),
  ('On your Mac. Each profile keeps its own cookies and logins apart, and passwords go to the Keychain.', 'No seu Mac. Cada perfil guarda os próprios cookies e logins, e as senhas vão para o Chaveiro.')),
]

GROUPS = [
 ('world', 'Browsing', 'Navegação', [
  ('Read Later', 'Ler Depois'), ('Site Options', 'Opções do Site'), ('Unread Counter', 'Contador de Não Lidos'),
  ('Sound Badge on Tabs', 'Selo de Som nas Abas'), ('Per-Tab Volume', 'Volume por Aba'), ('Memory Limit', 'Limite de Memória'),
  ('Double-Click to Rename', 'Renomear com Duplo Clique'), ('Bookmarks Bar', 'Barra de Favoritos'), ('Manage Bookmarks', 'Gerenciar Favoritos'),
  ('Markdown Reader', 'Leitor de Markdown'), ('Picture in Picture', 'Imagem Sobre Imagem'), ('Page Media', 'Mídias da Página'),
  ('Speed Test', 'Teste de Velocidade'), ('Site Notifications', 'Notificações dos Sites'), ('Your CSS and JavaScript', 'Seu CSS e JavaScript')]),
 ('sparkles', 'AI', 'IA', [
  ('Floating AI Button', 'Botão Flutuante de IA'), ('Act on the Page', 'Agir na Página'), ('AI Suggestions for Each Site', 'Sugestões da IA Para Cada Site'),
  ('Attachments', 'Anexos'), ('Reply to the AI', 'Responder à IA'), ('Dictation', 'Ditado'), ('Comment on Elements', 'Comentar Elementos'),
  ('Organize Tabs with AI', 'Organizar Abas com IA'), ('Organize Bookmarks with AI', 'Organizar Favoritos com IA'),
  ('Chats Outside Kite', 'Conversas Fora do Kite'), ('AI Usage', 'Consumo das IAs'), ('Telegram Bots', 'Bots do Telegram'),
  ('MCP Server', 'Servidor MCP'), ('Siri and Shortcuts', 'Siri e Atalhos')]),
 ('calendar', 'Meetings and Your Day', 'Reuniões e o Seu Dia', [
  ('Meetings Without Captions', 'Reunião sem Legendas'), ('Transcription on Your Mac', 'Transcrição no Mac'), ('In-Person Notes', 'Notas Presenciais'),
  ('Calendar', 'Agenda'), ('Next Event', 'Próximo Evento'), ('Tasks', 'Tarefas'), ('Remind Me of This Tab', 'Lembrar Desta Aba'),
  ('Personal Dashboard', 'Painel Pessoal'), ('Download Course Lessons', 'Baixar Aulas de Cursos')]),
 ('lock', 'Privacy and Sign In', 'Privacidade e Login', [
  ('Decoy Password', 'Senha de Fachada'), ('Open Link in Private Window', 'Abrir Link em Janela Privada'), ('Passwords at Sign In', 'Senhas no Login'),
  ('Smart Fields', 'Campos Inteligentes'), ('My Info in Forms', 'Meus Dados nos Formulários'), ('Cards With Touch ID', 'Cartões com Touch ID')]),
 ('adjustments', 'Make It Yours', 'Do Seu Jeito', [
  ('App Icon', 'Ícone do App'), ('English, Portuguese and Spanish', 'Português, Inglês e Espanhol'), ('Help Center', 'Central de Ajuda'),
  ('What\'s New', 'Novidades'), ('Report a Bug', 'Reportar Bug')]),
]

T = {
 'en': dict(lang='en', title='Kite, a Web Browser for Mac', desc='A light native web browser for Mac, with separate profiles, AI with your own account, Meet notes and much more.',
   other=('pt/', 'pt-BR', 'Português'), dl='Download', h1='The Light Web Browser for <span>Your <mark>Mac</mark></span>', main='Download for Mac',
   sub='Native, fast and calm. Profiles that keep to themselves, and your own AI right next to the page.',
   req='macOS 14 or later, Apple silicon. No account required.', alt='Kite on a MacBook Pro, showing its features one by one',
   tour='Kite features', pause='Pause', play='Play',
   moreT='More Ways to Make It Yours', prev='Previous', next='Next',
   lightT='Built to Stay Light', film='See Kite in Motion', filmalt='Kite feature film', faq='Questions', more='Everything in Kite',
   end='Ready to Fly?',
   credit='Screens taken from Kite running on a Mac. Pages shown: apple.com and Kite, on Wikipedia, CC BY-SA 4.0.', p=''),
 'pt': dict(lang='pt-BR', title='Kite, um Navegador para Mac', desc='Um navegador nativo e leve para Mac, com perfis separados, IA com a sua conta, notas do Meet e muito mais.',
   other=('../', 'en', 'English'), dl='Baixar', h1='O Navegador Leve para <span>o Seu <mark>Mac</mark></span>', main='Baixar para Mac',
   sub='Nativo, rápido e tranquilo. Perfis que não se misturam, e a sua IA bem ao lado da página.',
   req='macOS 14 ou mais recente, com Apple silicon. Não precisa de conta.', alt='O Kite num MacBook Pro, mostrando os recursos um a um',
   tour='Recursos do Kite', pause='Pausar', play='Continuar',
   moreT='Mais Jeitos de Usar o Kite', prev='Anterior', next='Próximo',
   lightT='Feito para Continuar Leve', film='Veja o Kite em Movimento', filmalt='Filme dos recursos do Kite', faq='Perguntas', more='Tudo no Kite',
   end='Pronto para Voar?',
   credit='Telas do Kite rodando num Mac, em inglês. Páginas na imagem: apple.com e Kite, na Wikipédia em inglês, CC BY-SA 4.0.', p='../'),
}
VERSION = open(SITE + '/index.html').read().split('<small>Beta ')[1].split('<')[0]

# Palco de cada cartão: as peças nas posições reais da janela, em pontos (metade dos pixels Retina).
def pc(p, name, x, y, cls=''):
    w, h = PECAS['size'][name]
    return f'<img class="pc {cls}" src="{p}pecas/{name}.webp" width="{w}" height="{h}" style="left:{x}px;top:{y}px" alt="" loading="lazy" decoding="async">'

CURSOR = '<svg class="cur" viewBox="0 0 22 30" aria-hidden="true"><path d="M2 2v22l6-6 4 9 4-2-4-9h8z"/></svg>'

def stage(kind, p):
    if kind == 'opcoes':
        return 448, 420, '', pc(p, 'fundo-opcoes', 0, 0) + pc(p, 'opcoes', 25, 52, 'pop') + pc(p, 'chave-on', 283, 181, 'chave') + CURSOR
    if kind == 'player':
        return 448, 420, '', pc(p, 'fundo-player', 0, 0) + pc(p, 'player', 91, 9, 'pop') + CURSOR
    if kind == 'ia':
        lines = ''.join(pc(p, n, x, y - 60, 'ln') for n, (x, y) in PECAS['pos'].items() if n != 'ia-00')
        return 414, 420, '#f4f4f4', (pc(p, 'fundo-ia', 0, 0) + '<div class="scroll">' + pc(p, 'ia-00', 9, 0, 'ask') +
                                     '<div class="dots"><i></i><i></i><i></i></div>' + lines + '</div>')
    if kind == 'meet':
        cards = ''.join(pc(p, f'meet-{n}', 12, y, 'ln') for n, y in enumerate([118, 186, 271, 356]))
        return 364, 420, '#f4f4f4', pc(p, 'meet-topo', 0, 0) + '<i class="rec" style="left:39px;top:17px"></i>' + cards
    if kind == 'privada':
        return 448, 420, '#25232f', (pc(p, 'priv-cadeado', 192, 124, 'lk') + pc(p, 'priv-titulo', 129, 204, 'ln') +
                                     pc(p, 'priv-sub', 139, 226, 'ln') + pc(p, 'priv-botao', 171, 260, 'btn') + CURSOR)
    if kind == 'memoria':
        return 547, 420, '#fff', (pc(p, 'mem-agora', 12, 12, 'ln') + '<div class="bar" style="left:22px;top:63px;width:503px"><i></i></div>' +
                                  pc(p, 'mem-botao', 382, 170, 'btn') + pc(p, 'mem-recursos', 12, 228, 'ln') + CURSOR)

def page(k):
    t = T[k]; i = 0 if k == 'en' else 1; p = t['p']
    cta = f'<div class="cta"><a class="btn main" href="{p}Kite.zip" download>{DL}{t["main"]}</a><small>{t["req"]}</small></div>'
    chips = '\n'.join(
        f'<button class="chip" type="button" role="tab" title="{name[i]}" data-scene="{s}" aria-selected="{"true" if n == 0 else "false"}">{icon(ic)}<span>{name[i]}</span><i class="bar"></i></button>'
        for n, (s, ic, name, d, *_) in enumerate(TOUR))
    caps = '\n'.join(f'<div class="cap" data-scene="{s}"{"" if n == 0 else " hidden"}><h2>{name[i]}</h2><p>{d[i]}</p></div>' for n, (s, ic, name, d, *_) in enumerate(TOUR))
    def card(n, kd, name, d):
        w, h, bg, inner = stage(kd, p)
        return (f'<article class="card" data-kind="{kd}"><span class="num">{n + 1:02d}</span><h3>{name[i]}</h3><p>{d[i]}</p>'
                f'<div class="stage" aria-hidden="true"><div class="st" style="width:{w}px;height:{h}px;background:{bg or "transparent"}">{inner}</div></div></article>')
    cards = '\n'.join(card(n, kd, name, d) for n, (kd, name, d) in enumerate(MORE))
    # Ícone de vidro em 3D: a mesma figura repetida em camadas, girando (o CSS faz o volume e o brilho).
    glass = lambda ic: '<div class="glass" aria-hidden="true"><div class="spin">' + ''.join(
        f'<svg viewBox="0 0 24 24" style="--i:{k}"><path d="{paths(ic)}"/></svg>' for k in range(14)) + '</div></div>'
    light = '\n'.join(f'<div class="lt">{glass(ic)}<h3>{name[i]}</h3><p>{d[i]}</p></div>' for ic, name, d in LIGHT)
    faq = '\n'.join(f'<details><summary>{q[i]}{icon("plus")}</summary><p>{a[i]}</p></details>' for q, a in FAQ)
    groups = '\n'.join(
        f'<div class="group"><h3>{icon(n)}{(en, pt)[i]}</h3><div class="chips">' + ''.join(f'<span>{html.escape(x[i], quote=False)}</span>' for x in items) + '</div></div>'
        for n, en, pt, items in GROUPS)
    seen = []
    for *_, steps in TOUR:
        seen += [x for x, _ in steps if x not in seen]
    shots = '\n'.join(
        f'<img class="shot{" on" if n == 0 else ""}" {"src" if n == 0 else "data-src"}="{p}telas/{x}.webp" width="2880" height="1800" alt=""{" fetchpriority=high" if n == 0 else ""}>'
        for n, x in enumerate(seen))
    menu = ''.join(f'<span>{m}</span>' for m in MENU[k])
    demo = dict(scenes=[dict(id=s, steps=st) for s, ic, nm, d, st in TOUR], pause=t['pause'], play=t['play'])
    data = json.dumps(demo, ensure_ascii=False, separators=(',', ':'))
    return f'''<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<link rel="icon" href="{p}icon.png">
<link rel="stylesheet" href="{p}style.css">
<script src="{p}vendor/motion.js" defer></script>
<script src="{p}demo.js" defer></script>
</head>
<body>
<header>
<div class="brand"><img src="{p}icon.png" alt="">Kite <small>Beta {VERSION}</small></div>
<nav><a class="btn" href="{t['other'][0]}" hreflang="{t['other'][1]}" lang="{t['other'][1]}">{t['other'][2]}</a><a class="btn quiet dl" href="{p}Kite.zip" download>{DL}{t['dl']}</a></nav>
</header>
<main>
<section class="hero">
<h1>{t['h1']}</h1>
<p class="sub">{t['sub']}</p>
{cta}
</section>
<section class="tour" aria-label="{t['tour']}">
<div class="mac" role="img" aria-label="{t['alt']}">
<img class="mesa" src="{p}telas/mesa.webp" width="2840" height="1893" alt="">
<div class="menubar"><b>Kite</b>{menu}<span class="mr">{icon('search')}{icon('wifi')}{icon('battery-3')}<span>{CLOCK[k]}</span></span></div>
<div class="win">
{shots}
</div>
<svg class="cursor" viewBox="0 0 22 30" aria-hidden="true"><path d="M2 2v22l6-6 4 9 4-2-4-9h8z"/></svg>
</div>
<div class="picker">
<div class="chiprow" role="tablist">
{chips}
</div>
<button class="playpause" type="button" aria-label="{t['pause']}">{filled('player-pause')}{filled('player-play')}</button>
</div>
<div class="caps" aria-live="polite">
{caps}
</div>
</section>
<section class="more">
<div class="more-head"><h2 class="title">{t['moreT']}</h2><div class="arrows"><button class="arrow" type="button" data-dir="-1" aria-label="{t['prev']}">{icon('chevron-left')}</button><button class="arrow" type="button" data-dir="1" aria-label="{t['next']}">{icon('chevron-right')}</button></div></div>
<div class="track">
{cards}
</div>
</section>
<section class="light">
<h2 class="title">{t['lightT']}</h2>
<div class="lights">
{light}
</div>
</section>
<section class="film">
<h2 class="title">{t['film']}</h2>
<video src="{p}film-{k}.mp4" poster="{p}film-{k}.jpg" width="1920" height="1080" controls playsinline preload="none" aria-label="{t['filmalt']}"></video>
</section>
<section class="faq">
<h2 class="title">{t['faq']}</h2>
{faq}
</section>
<section class="all">
<h2 class="title">{t['more']}</h2>
{groups}
</section>
<section class="end">
<img src="{p}icon.png" alt="" width="128" height="128">
<h2 class="title">{t['end']}</h2>
{cta}
</section>
</main>
<footer><p>{t['credit']}</p><div class="word" aria-hidden="true">Kite</div></footer>
<script type="application/json" id="kite-demo">{data}</script>
</body>
</html>
'''

open(SITE + '/index.html', 'w').write(page('en'))
open(SITE + '/pt/index.html', 'w').write(page('pt'))
print('ok', VERSION)
