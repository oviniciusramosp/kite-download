# Gera index.html (en) e pt/index.html do site de download a partir de um modelo só.
# O tour mostra os prints reais do Savanna (antes Kite) dentro do MacBook (telas/, feitas pelo tools/telas.py), e o demo.js troca e aproxima a câmera.
import re, os, sys, html, json
from seo import head, app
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

# Cartões numerados do carrossel. Os palcos são a interface do Kite redesenhada em vetor (tools/cartoes.py), animada pelo cartoes.js.
MORE = [
 ('opcoes', ('Options for Each Site', 'Opções de Cada Site'),
  ('Zoom, dark mode, ad blocking and permissions, one click away from the address bar.', 'Zoom, modo escuro, bloqueio e permissões, a um clique da barra de endereço.')),
 ('player', ('Media in the Top Bar', 'Mídia na Barra do Topo'),
  ('Music or video playing in a tab turns into a pill. Click it for the full player.', 'Música ou vídeo tocando numa aba vira uma pílula. Clique para abrir o player.')),
 ('ia', ('Ask About the Page', 'Pergunte Sobre a Página'),
  ('The AI reads the page you are on and answers right next to it.', 'A IA lê a página aberta e responde bem ao lado dela.')),
 ('meet', ('Meet Notes, Live', 'Notas do Meet ao Vivo'),
  ('Every line of the call lands in the panel while you talk, ready for the minutes.', 'Cada fala da reunião chega ao painel enquanto vocês conversam, pronta para a ata.')),
 ('privada', ('Locked When You Step Away', 'Trancada Quando Você Sai'),
  ('Private windows cover themselves and only come back with Touch ID.', 'As janelas privadas se cobrem e só voltam com o Touch ID.')),
 ('memoria', ('Memory You Can See', 'Memória à Vista'),
  ('See what Savanna uses right now and free it with one click.', 'Veja quanto o Savanna usa agora e libere com um clique.')),
]
from cartoes import build as cartoes

LIGHT = [
 ('cpu', ('Light on Memory', 'Leve na Memória'),
  ('Idle tabs hibernate and give memory back, and a feature you switch off uses nothing at all.', 'Abas paradas hibernam e devolvem a memória, e um recurso desligado não gasta nada.')),
 ('shield-check', ('Ads and Trackers, Blocked', 'Anúncios e Rastreadores Bloqueados'),
  ('The WebKit content blocker, the same as Safari, built in and set per site.', 'O bloqueador do WebKit, o mesmo do Safari, já vem pronto e se ajusta por site.')),
 ('brand-swift', ('Native, Not Chromium', 'Nativo, Sem Chromium'),
  ('Written in Swift with WebKit, the same engine as Safari. No Electron, no hidden copy of Chrome.', 'Feito em Swift com o WebKit, o mesmo motor do Safari. Sem Electron e sem um Chrome escondido.'))
]

FAQ = [
 (('Is Savanna free?', 'O Savanna é grátis?'),
  ('Yes, Savanna Browser is free while it is in beta. Download Savanna.dmg, drag Savanna to Applications and open it.', 'Sim, o Savanna Browser é grátis enquanto está em beta. Baixe o Savanna.dmg, arraste o Savanna para Aplicativos e abra.')),
 (('Is Savanna the same as Kite?', 'O Savanna é o mesmo que o Kite?'),
  ('Yes. Kite is now called Savanna Browser. It updates by itself, and your profiles, tabs and logins stay where they are.', 'Sim. O Kite agora se chama Savanna Browser. Ele se atualiza sozinho, e os seus perfis, abas e logins continuam onde estão.')),
 (('Which Macs does it run on?', 'Em quais Macs ele roda?'),
  ('Macs with Apple silicon on macOS 14 or later. Chrome extensions need macOS 15.4 or later.', 'Macs com Apple silicon no macOS 14 ou mais recente. As extensões do Chrome pedem o macOS 15.4 ou mais recente.')),
 (('Do I need an AI subscription?', 'Preciso de uma assinatura de IA?'),
  ('No. The AI is optional. When you want it, Savanna uses Claude Code or Codex already signed in on your Mac, Apple Intelligence or your own API keys.', 'Não. A IA é opcional. Quando você quiser, o Savanna usa o Claude Code ou o Codex que já estão no seu Mac, a Apple Intelligence ou as suas chaves de API.')),
 (('Can I bring my bookmarks?', 'Consigo trazer meus favoritos?'),
  ('Yes. Savanna imports bookmarks from Safari, Chrome, Arc, Brave, Edge and Vivaldi, into the profile you choose.', 'Sim. O Savanna importa os favoritos do Safari, Chrome, Arc, Brave, Edge e Vivaldi, para o perfil que você escolher.')),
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
  ('Chats Outside Savanna', 'Conversas Fora do Savanna'), ('AI Usage', 'Consumo das IAs'), ('Telegram Bots', 'Bots do Telegram'),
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
 'en': dict(lang='en', title='Savanna Browser, the Light Web Browser for Mac', desc='Savanna Browser (formerly Kite) is a light, native web browser for Mac with separate profiles, AI with your own account and Meet notes. Free in beta.',
   other=('pt/', 'pt-BR', 'Português'), docs='Docs', dl='Download', h1='The Light Web Browser for <span>Your <mark>Mac</mark></span>', main='Download for Mac',
   sub='Native, fast and calm. Profiles that keep to themselves, and your own AI right next to the page.',
   req='macOS 14 or later, Apple silicon. No account required.', alt='Savanna Browser on a MacBook Pro, showing its features one by one',
   tour='Savanna features', theme='Light or Dark Theme', pause='Pause', play='Play',
   moreT='More Ways to Make It Yours', prev='Previous', next='Next',
   lightT='Built to Stay Light', lightS='Hibernating tabs, a built-in blocker and native code keep Savanna quick on any Mac.', film='See Savanna in Motion', filmalt='Savanna Browser feature film', faq='Questions', more='Everything in Savanna',
   end='Ready to Explore?',
   credit='Screens taken from Savanna Browser running on a Mac. Pages shown: apple.com and Kite, on Wikipedia, CC BY-SA 4.0.', ogalt='Savanna Browser icon next to its window on a Mac, with the title The Light Web Browser for Your Mac', p=''),
 'pt': dict(lang='pt-BR', title='Savanna Browser, o Navegador Leve para Mac', desc='O Savanna Browser (antes Kite) é um navegador nativo e leve para Mac, com perfis separados, IA com a sua conta e notas do Meet. Grátis no beta.',
   other=('../', 'en', 'English'), docs='Documentação', dl='Baixar', h1='O Navegador Leve para <span>o Seu <mark>Mac</mark></span>', main='Baixar para Mac',
   sub='Nativo, rápido e tranquilo. Perfis que não se misturam, e a sua IA bem ao lado da página.',
   req='macOS 14 ou mais recente, com Apple silicon. Não precisa de conta.', alt='O Savanna Browser num MacBook Pro, mostrando os recursos um a um',
   tour='Recursos do Savanna', theme='Tema Claro ou Escuro', pause='Pausar', play='Continuar',
   moreT='Mais Jeitos de Usar o Savanna', prev='Anterior', next='Próximo',
   lightT='Feito para Continuar Leve', lightS='Abas que hibernam, bloqueio embutido e código nativo deixam o Savanna rápido em qualquer Mac.', film='Veja o Savanna em Movimento', filmalt='Filme dos recursos do Savanna Browser', faq='Perguntas', more='Tudo no Savanna',
   end='Pronto para Explorar?',
   credit='Telas do Savanna Browser rodando num Mac, em inglês. Páginas na imagem: apple.com e Kite, na Wikipédia em inglês, CC BY-SA 4.0.', ogalt='Ícone do Savanna Browser ao lado da janela dele num Mac, com o título O Navegador Leve para o Seu Mac', p='../'),
}
VERSION = open(SITE + '/index.html').read().split('<small>Beta ')[1].split('<')[0]

def page(k):
    t = T[k]; i = 0 if k == 'en' else 1; p = t['p']
    cta = f'<div class="cta"><a class="btn main" href="https://github.com/oviniciusramosp/kite-download/releases/latest/download/Savanna.dmg">{DL}{t["main"]}</a><small>{t["req"]}</small></div>'
    chips = '\n'.join(
        f'<button class="chip" type="button" role="tab" title="{name[i]}" data-scene="{s}" aria-selected="{"true" if n == 0 else "false"}">{icon(ic)}<span>{name[i]}</span><i class="bar"></i></button>'
        for n, (s, ic, name, d, *_) in enumerate(TOUR))
    caps = '\n'.join(f'<div class="cap" data-scene="{s}"{"" if n == 0 else " hidden"}><h2>{name[i]}</h2><p>{d[i]}</p></div>' for n, (s, ic, name, d, *_) in enumerate(TOUR))
    S = cartoes(icon, filled, k)
    def card(n, kd, name, d):
        return (f'<article class="card" data-kind="{kd}"><span class="num">{n + 1:02d}</span><h3>{name[i]}</h3><p>{d[i]}</p>'
                f'<div class="stage" aria-hidden="true"><div class="st">{S[kd]}</div></div></article>')
    cards = '\n'.join(card(n, kd, name, d) for n, (kd, name, d) in enumerate(MORE))
    # Ícone de vidro em 3D: a mesma figura repetida em camadas, girando (o CSS faz o volume e o brilho).
    VID = {'cpu': 'chip', 'shield-check': 'shield', 'brand-swift': 'swift'}
    light = '\n'.join(f'<div class="lt"><div class="ltstage"><canvas data-vidro="{VID[ic]}" aria-hidden="true"></canvas></div><div class="lttext"><h3>{name[i]}</h3><p>{d[i]}</p></div></div>' for ic, name, d in LIGHT)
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
    seo = head(k, {'en': '', 'pt': 'pt/'}, t['title'], t['desc'], p, f'og-{k}.png', t['ogalt'],
               app(k, t['desc'], VERSION, [(q[i], a[i]) for q, a in FAQ]))
    data = json.dumps(demo, ensure_ascii=False, separators=(',', ':'))
    return f'''<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
{seo}
<script>(function(){{var r=document.documentElement,m;try{{m=localStorage.getItem('kite-theme')}}catch(e){{}}if(m)r.dataset.theme=m;if(m?m=='dark':matchMedia('(prefers-color-scheme: dark)').matches)r.classList.add('dark-on')}})()</script>
<link rel="stylesheet" href="{p}style.css">
<link rel="stylesheet" href="{p}cartoes.css">
<script src="{p}vendor/motion.js" defer></script>
<script src="{p}demo.js" defer></script>
<script src="{p}cartoes.js" defer></script>
<script src="{p}vidro.js" defer></script>
</head>
<body>
<header>
<div class="brand"><img src="{p}icon.png" alt="" width="40" height="40">Savanna <small>Beta {VERSION}</small></div>
<nav><button class="btn theme" type="button" aria-label="{t['theme']}">{icon('sun')}{icon('moon')}</button><a class="btn" href="docs/">{t['docs']}</a><a class="btn" href="{t['other'][0]}" hreflang="{t['other'][1]}" lang="{t['other'][1]}">{t['other'][2]}</a><a class="btn quiet dl" href="https://github.com/oviniciusramosp/kite-download/releases/latest/download/Savanna.dmg">{DL}{t['dl']}</a></nav>
</header>
<main>
<section class="tour" aria-label="{t['tour']}">
<div class="pin">
<div class="intro">
<h1>{t['h1']}</h1>
<p class="sub">{t['sub']}</p>
{cta}
</div>
<div class="mac" role="img" aria-label="{t['alt']}">
<img class="mesa" src="{p}telas/mesa.webp" width="2840" height="1893" alt="">
<div class="menubar"><b>Savanna Browser</b>{menu}<span class="mr">{icon('search')}{icon('wifi')}{icon('battery-3')}<span>{CLOCK[k]}</span></span></div>
<div class="win">
{shots}
</div>
<svg class="cursor" viewBox="0 0 24 32" aria-hidden="true"><path d="M3.5 2.5v22.2l5.3-5.1 3.6 8.4 3.9-1.7-3.6-8.2h7.4z"/></svg>
</div>
<div class="dock">
<div class="picker">
<div class="chiprow" role="tablist">
{chips}
</div>
<button class="playpause" type="button" aria-label="{t['pause']}">{filled('player-pause')}{filled('player-play')}</button>
</div>
<div class="caps" aria-live="polite">
{caps}
</div>
</div>
</div>
</section>
<section class="more">
<div class="more-head"><h2 class="title">{t['moreT']}</h2><div class="arrows"><button class="arrow" type="button" data-dir="-1" aria-label="{t['prev']}">{icon('chevron-left')}</button><button class="arrow" type="button" data-dir="1" aria-label="{t['next']}">{icon('chevron-right')}</button></div></div>
<div class="track">
{cards}
</div>
</section>
<section class="light">
<div class="lead"><h2>{t['lightT']}</h2><p>{t['lightS']}</p></div>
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
<footer><p>{t['credit']}</p><div class="word" aria-hidden="true">Savanna</div></footer>
<script type="application/json" id="kite-demo">{data}</script>
</body>
</html>
'''

open(SITE + '/index.html', 'w').write(page('en'))
open(SITE + '/pt/index.html', 'w').write(page('pt'))
print('ok', VERSION)
