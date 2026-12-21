# Gera index.html (en) e pt/index.html do site de download a partir de um modelo só.
# Estrutura no padrão do shotbase.com: o filme no topo, logo depois do título e do botão de baixar,
# e depois os argumentos do produto, cada um com um print real do Savanna (telas/*.webp).
import re, os, sys, html, json
from seo import head, app
ICD = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'filme/node_modules/@tabler/icons/icons/')
SITE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
DMG = 'https://github.com/oviniciusramosp/kite-download/releases/latest/download/Savanna.dmg'

def paths(n, kind='outline'):
    s = open(ICD + kind + '/' + n + '.svg').read()
    return ''.join(re.findall(r'<path d="([^"]+)"', s))

def icon(n):
    return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="' + paths(n) + '"/></svg>'

def filled(n):
    return '<svg class="fill" viewBox="0 0 24 24" aria-hidden="true"><path d="' + paths(n, 'filled') + '"/></svg>'

DL = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 17v2a2 2 0 0 0 2 2h12a2 2 0 0 0 2 -2v-2M7 11l5 5l5 -5M12 4l0 12"/></svg>'

# Recorte de cada print (2880 x 1800): zoom e o ponto que fica parado (x e y de 0 a 100), para a parte que importa aparecer grande.
CROP = {
 '02b-perfis': (1.9, 0, 0), '04-grupos': (2.0, 0, 20), '03-ia': (1.9, 100, 0), '11-notas-meet': (1.9, 100, 0),
 '09b-privada-trancada': (1.5, 50, 50), '07-bloqueio': (1.7, 22, 30), '10-memoria': (1.7, 66, 56),
 '06-escuro': (1.25, 70, 20), '08b-player-aberto': (2.2, 84, 0), '05-opcoes-do-site': (2.0, 38, 10),
}

def shot(p, name, alt, eager=False):
    z, x, y = CROP[name]
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<figure class="shot" style="--z:{z};--x:{x}%;--y:{y}%"><img src="{p}telas/{name}.webp" width="2880" height="1800" '
            f'alt="{html.escape(alt)}" {load}></figure>')

# Capítulos da página: a âncora, o ícone da aba, o nome da aba e o título da seção.
CHAPTERS = [
 ('profiles', 'user-circle', ('Profiles', 'Perfis'), ('Every Part of Your Life in Its Own Profile', 'Cada Parte da Sua Vida no Seu Perfil')),
 ('ai', 'sparkles', ('AI', 'IA'), ('Your Own AI, Right Next to the Page', 'A Sua IA, Bem ao Lado da Página')),
 ('meetings', 'microphone', ('Meetings', 'Reuniões'), ('Meetings That Write Their Own Notes', 'Reuniões Que Escrevem as Próprias Notas')),
 ('privacy', 'shield-check', ('Privacy', 'Privacidade'), ('Private by Default. Locked When You Step Away.', 'Privado por Padrão. Trancado Quando Você Sai.')),
 ('light', 'feather', ('Light', 'Leveza'), ('Light on Memory. Native to Your Mac.', 'Leve na Memória. Nativo do Seu Mac.')),
]

# Blocos com print: capítulo, print, título, frase e três pontos.
BLOCKS = [
 ('profiles', '02b-perfis', ('Separate Profiles', 'Perfis Separados'),
  ('Work, home and side projects never mix. Each profile keeps its own tabs, logins and color.', 'Trabalho, casa e projetos nunca se misturam. Cada perfil tem as próprias abas, logins e cor.'),
  [('Switch with one click at the bottom of the sidebar', 'Troque com um clique no pé da barra lateral'),
   ('Cookies and sessions kept apart, so two accounts live side by side', 'Cookies e sessões separados, duas contas lado a lado'),
   ('A color for each profile, so you always know where you are', 'Uma cor para cada perfil, para saber sempre onde você está')]),
 ('profiles', '04-grupos', ('Tab Groups That Stay Tidy', 'Grupos de Abas Sempre Arrumados'),
  ('Folders and subfolders for your tabs, pinned sites on top, and an AI that sorts the mess for you.', 'Pastas e subpastas para as abas, sites fixos no topo e uma IA que arruma a bagunça para você.'),
  [('Drag tabs into folders, or ask the AI to organize them', 'Arraste abas para pastas, ou peça para a IA organizar'),
   ('Unread counters on Gmail, Slack and WhatsApp tabs', 'Contador de não lidos nas abas do Gmail, Slack e WhatsApp'),
   ('Read Later keeps what you want to see, then closes the tab', 'Ler Depois guarda o que você quer ver e fecha a aba')]),
 ('ai', '03-ia', ('Ask About the Page', 'Pergunte Sobre a Página'),
  ('Claude Code and Codex open beside the page, with the subscription you already pay for.', 'Claude Code e Codex abertos ao lado da página, com a assinatura que você já paga.'),
  [('Summaries, answers and translations of the page you are on', 'Resumos, respostas e traduções da página aberta'),
   ('Act on the Page fills forms and clicks for you, only when you allow it', 'Agir na Página preenche e clica por você, só quando você deixa'),
   ('Also works with Apple Intelligence or your own API keys', 'Também funciona com a Apple Intelligence ou as suas chaves de API')]),
 ('meetings', '11-notas-meet', ('Meet Notes, Live', 'Notas do Meet ao Vivo'),
  ('Every line of the call lands in the panel while you talk. When it ends, the AI writes the minutes and the tasks.', 'Cada fala da reunião chega ao painel enquanto vocês conversam. No fim, a IA escreve a ata e as tarefas.'),
  [('Transcription on your Mac for calls without captions', 'Transcrição no Mac para reuniões sem legenda'),
   ('Your calendar in the sidebar, with Join in the right profile', 'A agenda na barra lateral, com Entrar no perfil certo'),
   ('In-person notes, dictated and turned into Markdown', 'Notas presenciais, ditadas e viradas em Markdown')]),
]

# Os dois cartões lado a lado de Privacidade.
PRIVACY = [
 ('09b-privada-trancada', ('Touch ID for Private Windows', 'Touch ID nas Janelas Privadas'),
  ('Nothing is saved, and the window covers itself when you step away.', 'Nada fica salvo, e a janela se cobre quando você sai.')),
 ('07-bloqueio', ('Ads and Trackers, Blocked', 'Anúncios e Rastreadores Bloqueados'),
  ('The WebKit content blocker, the same as Safari, built in and set per site.', 'O bloqueador do WebKit, o mesmo do Safari, já vem pronto e se ajusta por site.')),
]

# Grade de seis da Leveza, embaixo do print de memória.
LIGHT = [
 ('zzz', ('Tabs That Hibernate', 'Abas Que Hibernam'), ('Tabs you are not using sleep and give their memory back.', 'Abas paradas dormem e devolvem a memória.')),
 ('toggle-left', ('Off Means Off', 'Desligado É Desligado'), ('A feature you switch off uses nothing at all.', 'Um recurso desligado não gasta nada.')),
 ('brand-swift', ('Native, Not Chromium', 'Nativo, Sem Chromium'), ('Swift and WebKit, the engine of Safari. No Electron.', 'Swift e WebKit, o motor do Safari. Sem Electron.')),
 ('gauge', ('Memory You Can See', 'Memória à Vista'), ('See what Savanna uses right now and free it in one click.', 'Veja quanto o Savanna usa agora e libere com um clique.')),
 ('ruler-measure', ('Limits per Site', 'Limite por Site'), ('Heavy sites reload before they slow your Mac down.', 'Sites pesados recarregam antes de pesar no Mac.')),
 ('lock', ('Your Data Stays Here', 'Seus Dados Ficam Aqui'), ('Profiles live on your Mac and passwords go to the Keychain.', 'Os perfis ficam no Mac e as senhas vão para o Chaveiro.')),
]

# Três cartões de "Do Seu Jeito".
YOURS = [
 ('06-escuro', ('Dark Mode on Every Site', 'Modo Escuro em Todo Site'), ('Even the sites that never had one.', 'Até nos sites que nunca tiveram.')),
 ('08b-player-aberto', ('Music in the Top Bar', 'Música na Barra do Topo'), ('A pill for your tabs, Spotify and Music.', 'Uma pílula para as abas, o Spotify e o Music.')),
 ('05-opcoes-do-site', ('Options for Each Site', 'Opções de Cada Site'), ('Zoom, permissions and blocking from the lock.', 'Zoom, permissões e bloqueio pelo cadeado.')),
]

# Funciona com o que a pessoa já usa (a faixa de "logos" do topo, em texto).
WORKS = ['Claude Code', 'Codex', 'Apple Intelligence', ('Chrome Extensions', 'Extensões do Chrome'), 'Safari', 'Arc', 'Google Meet', 'Telegram']

STEPS = [
 (('Download and Drag', 'Baixe e Arraste'), ('Open Savanna.dmg and drag Savanna to Applications. No account to create.', 'Abra o Savanna.dmg e arraste o Savanna para Aplicativos. Sem conta para criar.')),
 (('Bring Your Bookmarks', 'Traga os Favoritos'), ('Import from Safari, Chrome, Arc, Brave, Edge or Vivaldi into the profile you choose.', 'Importe do Safari, Chrome, Arc, Brave, Edge ou Vivaldi para o perfil que escolher.')),
 (('Connect Your AI', 'Conecte a Sua IA'), ('Optional. Savanna finds Claude Code and Codex already signed in on your Mac.', 'Opcional. O Savanna acha o Claude Code e o Codex que já estão no seu Mac.')),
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

T = {
 'en': dict(lang='en', title='Savanna Browser, the Light Web Browser for Mac', desc='Savanna Browser (formerly Kite) is a light, native web browser for Mac with separate profiles, AI with your own account and Meet notes. Free in beta.',
   other=('pt/', 'pt-BR', 'Português'), docs='Docs', features='Features', faqn='FAQ', dl='Download', main='Download for Mac',
   h1='The Light Web Browser for Your Mac', sub='Native, fast and calm. Profiles that keep to themselves, and your own AI right next to the page.',
   req='Free in beta · macOS 14 or later · Apple silicon', sound='Watch With Sound', filmalt='Savanna Browser feature film',
   works='Works with what you already use', statement='Savanna isn’t just for browsing. It’s for everything around it.',
   yoursT='Make It Yours', stepsT='Up and Running in a Minute', faq='Questions', end='Make More of Every Tab', endS='Free while in beta. Updates itself.',
   theme='Light or Dark Theme', tag='The light web browser for Mac.',
   credit='Screens taken from Savanna Browser running on a Mac. Pages shown: apple.com and Kite, on Wikipedia, CC BY-SA 4.0.',
   ogalt='Savanna Browser icon next to its window on a Mac, with the title The Light Web Browser for Your Mac', p=''),
 'pt': dict(lang='pt-BR', title='Savanna Browser, o Navegador Leve para Mac', desc='O Savanna Browser (antes Kite) é um navegador nativo e leve para Mac, com perfis separados, IA com a sua conta e notas do Meet. Grátis no beta.',
   other=('../', 'en', 'English'), docs='Documentação', features='Recursos', faqn='Perguntas', dl='Baixar', main='Baixar para Mac',
   h1='O Navegador Leve para o Seu Mac', sub='Nativo, rápido e tranquilo. Perfis que não se misturam, e a sua IA bem ao lado da página.',
   req='Grátis no beta · macOS 14 ou mais recente · Apple silicon', sound='Ver com Som', filmalt='Filme dos recursos do Savanna Browser',
   works='Funciona com o que você já usa', statement='O Savanna não é só para navegar. É para tudo em volta disso.',
   yoursT='Do Seu Jeito', stepsT='Pronto em um Minuto', faq='Perguntas', end='Tire Mais de Cada Aba', endS='Grátis no beta. Se atualiza sozinho.',
   theme='Tema Claro ou Escuro', tag='O navegador leve para Mac.',
   credit='Telas do Savanna Browser rodando num Mac, em inglês. Páginas na imagem: apple.com e Kite, na Wikipédia em inglês, CC BY-SA 4.0.',
   ogalt='Ícone do Savanna Browser ao lado da janela dele num Mac, com o título O Navegador Leve para o Seu Mac', p='../'),
}
VERSION = open(SITE + '/index.html').read().split('<small>Beta ')[1].split('<')[0]

def page(k):
    t = T[k]; i = 0 if k == 'en' else 1; p = t['p']
    tr = lambda x: x if isinstance(x, str) else x[i]
    cta = f'<div class="cta"><a class="btn main" href="{DMG}">{DL}{t["main"]}</a><small>{t["req"]}</small></div>'

    def block(n, b):
        _, name, h, d, pts = b
        lis = ''.join(f'<li>{icon("check")}{x[i]}</li>' for x in pts)
        return (f'<div class="block{" flip" if n % 2 else ""} reveal"><div class="copy"><h3>{h[i]}</h3><p>{d[i]}</p><ul>{lis}</ul></div>'
                f'{shot(p, name, h[i])}</div>')

    def chapter(cid):
        c = next(c for c in CHAPTERS if c[0] == cid)
        return f'<div class="chead reveal"><span class="kicker">{icon(c[1])}{c[2][i]}</span><h2>{c[3][i]}</h2></div>'

    blocks = {cid: '\n'.join(block(n, b) for n, b in enumerate(x for x in BLOCKS if x[0] == cid)) for cid, *_ in CHAPTERS}
    tabs = ''.join(f'<a class="tab" href="#{c}" aria-label="{n[i]}">{icon(ic)}<span>{n[i]}</span></a>' for c, ic, n, _ in CHAPTERS)
    works = ''.join(f'<span>{tr(w)}</span>' for w in WORKS)
    privacy = '\n'.join(f'<div class="card reveal">{shot(p, s, h[i])}<h3>{h[i]}</h3><p>{d[i]}</p></div>' for s, h, d in PRIVACY)
    light = '\n'.join(f'<div class="cell reveal">{icon(ic)}<h3>{h[i]}</h3><p>{d[i]}</p></div>' for ic, h, d in LIGHT)
    yours = '\n'.join(f'<div class="card reveal">{shot(p, s, h[i])}<h3>{h[i]}</h3><p>{d[i]}</p></div>' for s, h, d in YOURS)
    steps = '\n'.join(f'<li class="reveal"><span class="n">{n + 1:02d}</span><h3>{h[i]}</h3><p>{d[i]}</p></li>' for n, (h, d) in enumerate(STEPS))
    faq = '\n'.join(f'<details><summary>{q[i]}{icon("plus")}</summary><p>{a[i]}</p></details>' for q, a in FAQ)
    seo = head(k, {'en': '', 'pt': 'pt/'}, t['title'], t['desc'], p, f'og-{k}.png', t['ogalt'],
               app(k, t['desc'], VERSION, [(q[i], a[i]) for q, a in FAQ]))
    return f'''<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
{seo}
<script>(function(){{var r=document.documentElement,m;try{{m=localStorage.getItem('kite-theme')}}catch(e){{}}if(m)r.dataset.theme=m}})()</script>
<link rel="stylesheet" href="{p}style.css">
<script src="{p}site.js" defer></script>
</head>
<body>
<header class="top">
<a class="brand" href="./"><img src="{p}icon.png" alt="" width="32" height="32">Savanna <small>Beta {VERSION}</small></a>
<nav class="links"><a href="#features">{t['features']}</a><a href="#faq">{t['faqn']}</a><a href="docs/">{t['docs']}</a><a href="{t['other'][0]}" hreflang="{t['other'][1]}" lang="{t['other'][1]}">{t['other'][2]}</a></nav>
<div class="actions"><button class="icon-btn theme" type="button" aria-label="{t['theme']}">{icon('sun')}{icon('moon')}</button><a class="btn small" href="{DMG}">{DL}{t['dl']}</a></div>
</header>
<main>
<section class="hero">
<div class="glow" aria-hidden="true"></div>
<img class="appicon" src="{p}icon.png" alt="" width="72" height="72">
<h1>{t['h1']}</h1>
<p class="sub">{t['sub']}</p>
{cta}
<div class="film">
<video src="{p}film-{k}.mp4" poster="{p}film-{k}.jpg" width="1920" height="1080" muted loop playsinline preload="metadata" aria-label="{t['filmalt']}"></video>
<button class="sound" type="button">{filled('player-play')}<span>{t['sound']}</span></button>
</div>
</section>
<section class="works">
<p>{t['works']}</p>
<div class="names">{works}</div>
</section>
<section class="statement" id="features">
<h2 class="reveal">{t['statement']}</h2>
<nav class="tabs" aria-label="{t['features']}">{tabs}</nav>
</section>
<section class="chapter" id="profiles">
{chapter('profiles')}
{blocks['profiles']}
</section>
<section class="chapter" id="ai">
{chapter('ai')}
{blocks['ai']}
</section>
<section class="chapter" id="meetings">
{chapter('meetings')}
{blocks['meetings']}
</section>
<section class="chapter" id="privacy">
{chapter('privacy')}
<div class="pair">
{privacy}
</div>
</section>
<section class="chapter" id="light">
{chapter('light')}
<div class="wide reveal">{shot(p, '10-memoria', CHAPTERS[4][3][i])}</div>
<div class="grid">
{light}
</div>
</section>
<section class="chapter yours">
<div class="chead reveal"><h2>{t['yoursT']}</h2></div>
<div class="trio">
{yours}
</div>
</section>
<section class="chapter steps">
<div class="chead reveal"><h2>{t['stepsT']}</h2></div>
<ol>
{steps}
</ol>
</section>
<section class="faq" id="faq">
<h2 class="reveal">{t['faq']}</h2>
{faq}
</section>
<section class="end">
<img src="{p}icon.png" alt="" width="112" height="112">
<h2>{t['end']}</h2>
<p class="sub">{t['endS']}</p>
{cta}
</section>
</main>
<footer>
<div class="fbrand"><img src="{p}icon.png" alt="" width="28" height="28"><b>Savanna</b><span>{t['tag']}</span></div>
<nav><a href="{DMG}">{t['dl']}</a><a href="docs/">{t['docs']}</a><a href="#faq">{t['faqn']}</a><a href="{t['other'][0]}" hreflang="{t['other'][1]}" lang="{t['other'][1]}">{t['other'][2]}</a></nav>
<p class="credit">{t['credit']}</p>
</footer>
</body>
</html>
'''

open(SITE + '/index.html', 'w').write(page('en'))
open(SITE + '/pt/index.html', 'w').write(page('pt'))
print('ok', VERSION)
