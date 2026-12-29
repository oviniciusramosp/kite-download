# Gera index.html (en) e pt/index.html do site de download a partir de um modelo só.
# Estrutura no padrão do shotbase.com: o filme no topo, logo depois do título e do botão de baixar,
# e depois os argumentos do produto, cada um com um print real do Savanna (telas/*.webp).
import re, os, sys, html, json
from seo import head, app
from topo import topo
from cenas import cena, pagina as pagina_cena, POR_PRINT, ROTEIROS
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

def shot(p, name, alt, eager=False, k='en'):
    # Os argumentos com cena animada mostram a função acontecendo (tools/cenas.py) no lugar do print.
    if name in POR_PRINT:
        return cena(POR_PRINT[name], k, p)
    z, x, y = CROP[name]
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<figure class="shot" data-p style="--z:{z};--x:{x}%;--y:{y}%"><img src="{p}telas/{name}.webp" width="2880" height="1800" '
            f'alt="{html.escape(alt)}" {load}></figure>')

# Capítulos da página: a âncora, o ícone da aba, o nome da aba e o título da seção.
# A história: cansou de navegador cheio de firula? O Savanna junta o melhor do Chrome com o motor do Safari,
# feito para quem vive com IA, com memória sobrando para ela, o dia inteiro num lugar e o perfil certo sempre.
CHAPTERS = [
 ('ai', 'sparkles', ('AI', 'IA'), ('An AI That Sees the Page You’re On', 'Uma IA que Vê a Página em que Você Está')),
 ('memory', 'cpu', ('Memory', 'Memória'), ('Idle Tabs Hand Their Memory to Your AI', 'Aba Parada Devolve a Memória para a Sua IA')),
 ('day', 'calendar', ('Your Day', 'Seu Dia'), ('Your Whole Day Without Leaving the Browser', 'O Seu Dia Inteiro sem Sair do Navegador')),
 ('profiles', 'user-circle', ('Profiles', 'Perfis'), ('The Right Profile, Every Time', 'O Perfil Certo, Sempre')),
 ('privacy', 'shield-check', ('Privacy', 'Privacidade'), ('Ads Blocked and Private Windows Locked', 'Anúncios Bloqueados e Janelas Privadas Trancadas')),
]

# O melhor dos dois lados: o que a pessoa gosta no Chrome e no Dia, e o que só o motor do Safari dá.
MIX = [
 (('chrome', 'dia'), ('From Chrome and Dia', 'Do Chrome e do Dia'), [
  ('Profiles that keep every login apart', 'Perfis que separam cada login'),
  ('Chrome extensions from the Web Store', 'Extensões do Chrome, da Chrome Web Store'),
  ('Tab groups, folders and pinned sites', 'Grupos de abas, pastas e sites fixos'),
  ('AI right next to the page', 'IA bem ao lado da página')]),
 (('safari',), ('From Safari', 'Do Safari'), [
  ('WebKit, the engine Apple tunes for the Mac', 'WebKit, o motor que a Apple afina para o Mac'),
  ('Native Swift, with no Chromium or Electron inside', 'Swift nativo, sem Chromium nem Electron por dentro'),
  ('Light on memory, made for Apple silicon', 'Leve na memória, feito para Apple silicon'),
  ('Passwords in the Keychain and Touch ID', 'Senhas no Chaveiro e Touch ID')]),
]

# Blocos com print: capítulo, print, título, frase e três pontos.
BLOCKS = [
 ('ai', '03-ia', ('Claude and Codex Next to the Page', 'Claude e Codex ao Lado da Página'),
  ('Savanna talks to the Claude Code and Codex on your Mac, with the subscription you already pay for. No extension to install, and an API key works too.', 'O Savanna conversa com o Claude Code e o Codex do seu Mac, na assinatura que você já paga. Não tem extensão para instalar, e uma chave de API também serve.'),
  [('Always one click away, next to any page', 'Sempre a um clique, ao lado de qualquer página'),
   ('Reads the page, sums it up and answers about it', 'Lê a página, resume e responde sobre ela'),
   ('Act on the Page fills and clicks for you, only when you allow it', 'Agir na Página preenche e clica por você, só quando você deixa')]),
 ('day', '11-notas-meet', ('Meet Notes With No Bot in the Call', 'Notas do Meet sem Robô na Reunião'),
  ('While you talk, Savanna reads the Google Meet captions and writes down who said what, with screenshots of the screen, for your AI to read later.', 'Enquanto vocês conversam, o Savanna lê as legendas do Google Meet e anota quem disse o quê, com prints da tela, para a sua IA ler depois.'),
  [('Minutes and tasks written by your AI when the call ends', 'Ata e tarefas escritas pela sua IA no fim da reunião'),
   ('Transcription on your Mac when a call has no captions', 'Transcrição no Mac quando a reunião não tem legenda'),
   ('Saved to your folder as soon as you leave', 'Salva na sua pasta assim que você sai')]),
 ('profiles', '02b-perfis', ('Links Open Where They Belong', 'Links Abrem Onde Devem'),
  ('A link with your work email opens in Work. Pick a profile for any site and it always opens there, even from Slack or Mail.', 'Um link com o seu e-mail do trabalho abre no Trabalho. Escolha um perfil para um site e ele abre sempre lá, mesmo vindo do Slack ou do Mail.'),
  [('Each profile keeps its own logins, tabs and color', 'Cada perfil tem os próprios logins, abas e cor'),
   ('Two Google accounts side by side, no signing out', 'Duas contas do Google lado a lado, sem sair de nenhuma'),
   ('Meetings join in the profile of their calendar', 'Reuniões entram no perfil da agenda delas')]),
 ('profiles', '04-grupos', ('Bookmarks and Read Later', 'Favoritos e Ler Depois'),
  ('Bookmarks are for the sites you open every day. Read Later holds the article you’ll read once, and it leaves the list when you check it off.', 'Favoritos são os sites que você abre todo dia. O Ler Depois guarda aquele artigo que você vai ler uma vez, e ele sai da lista quando você marca como lido.'),
  [('Save to Read Later with ⇧⌘L and the tab closes', 'Salve no Ler Depois com ⇧⌘L e a aba fecha'),
   ('Folders and subfolders, sorted by the AI if you want', 'Pastas e subpastas, arrumadas pela IA se você quiser'),
   ('Import from Safari, Chrome, Arc, Brave, Edge and Vivaldi', 'Importe do Safari, Chrome, Arc, Brave, Edge e Vivaldi')]),
]

# Configurar com a IA: pedidos de exemplo, como numa conversa.
ASKS = [
 ('Create a Work profile in blue and a Personal one in green', 'Crie um perfil Trabalho em azul e um Pessoal em verde'),
 ('Bring my Chrome bookmarks into Work', 'Traga os favoritos do Chrome para o Trabalho'),
 ('Turn off everything I don’t use', 'Desligue tudo que eu não uso'),
 ('I have 8 GB, save as much memory as you can', 'Tenho 8 GB, economize o máximo de memória'),
]

# Grade de três da Memória, embaixo do print.
MEMORY = [
 ('snowflake', ('Idle Tabs Freeze', 'Abas Paradas Congelam'), ('Tabs you are not using freeze and hand their memory back to your AI and your apps.', 'As abas que você não está usando congelam e devolvem a memória para a sua IA e os seus apps.')),
 ('toggle-left', ('Off Means Off', 'Desligado É Desligado'), ('Every feature can be switched off, and then it uses nothing at all.', 'Todo recurso pode ser desligado, e aí não gasta nada.')),
 ('gauge', ('Memory You Can See', 'Memória à Vista'), ('See what Savanna uses right now and free it in one click.', 'Veja quanto o Savanna usa agora e libere com um clique.')),
]

# Grade de três do Seu Dia, embaixo das Notas do Meet.
DAY = [
 ('calendar', ('Calendar Built In', 'Agenda Embutida'), ('Every account from your Mac’s Calendar in a side panel, and Join opens the meeting in the right profile.', 'As contas do Calendário do Mac num painel ao lado, e o Entrar abre a reunião no perfil certo.')),
 ('checkbox', ('Tasks in Sync', 'Tarefas Sincronizadas'), ('Each profile has its own tasks, and they show up on your iPhone through Reminders.', 'Cada perfil tem as próprias tarefas, e elas aparecem no iPhone pelo Lembretes.')),
 ('notes', ('Notes Anytime', 'Notas a Qualquer Hora'), ('Press ⌥⌘N, talk or type, and the AI turns it into a clean note for Apple Notes.', 'Aperte ⌥⌘N, fale ou escreva, e a IA transforma numa nota pronta para o Notas.')),
]

# Os dois cartões lado a lado de Privacidade.
PRIVACY = [
 ('09b-privada-trancada', ('Touch ID for Private Windows', 'Touch ID nas Janelas Privadas'),
  ('Nothing is saved, and the window covers itself when you step away.', 'Nada fica salvo, e a janela se cobre quando você sai.')),
 ('07-bloqueio', ('Ads and Trackers, Blocked', 'Anúncios e Rastreadores Bloqueados'),
  ('The WebKit content blocker, the same as Safari, built in and set per site.', 'O bloqueador do WebKit, o mesmo do Safari, já vem pronto e se ajusta por site.')),
]

# Funciona com o que a pessoa já usa: o ícone de cada app (apps/*.png, exportados do Mac pelo NSWorkspace) com um check,
# passando num marquee. Quem não tem app no Mac (a Apple Intelligence e o Meet) usa um ícone do Tabler num quadrado.
WORKS = [
 ('claude', None, 'Claude Code'), ('codex', None, 'Codex'), ('apple-intelligence', 'sparkles', 'Apple Intelligence'),
 ('chrome', None, ('Chrome Extensions', 'Extensões do Chrome')), ('meet', 'video', 'Google Meet'),
 ('calendario', None, ('Calendar', 'Calendário')), ('lembretes', None, ('Reminders', 'Lembretes')), ('notas', None, ('Notes', 'Notas')),
 ('telegram', None, 'Telegram'),
]

STEPS = [
 (('Download and Drag', 'Baixe e Arraste'), ('Open Savanna.dmg and drag Savanna to Applications. You don’t need an account.', 'Abra o Savanna.dmg e arraste o Savanna para Aplicativos. Você não precisa criar conta.')),
 (('Connect Your AI', 'Conecte a Sua IA'), ('Savanna finds Claude Code and Codex already signed in on your Mac. Or add an API key.', 'O Savanna acha o Claude Code e o Codex que já estão no seu Mac. Ou use uma chave de API.')),
 (('Ask It to Set Up', 'Peça para Configurar'), ('Tell the AI how you work and it sets up your profiles and bookmarks for you.', 'Conte para a IA como você trabalha e ela monta os seus perfis e favoritos.')),
]

FAQ = [
 (('Is Savanna free?', 'O Savanna é grátis?'),
  ('Yes, Savanna Browser is free while it is in beta. Download Savanna.dmg, drag Savanna to Applications and open it.', 'Sim, o Savanna Browser é grátis enquanto está em beta. Baixe o Savanna.dmg, arraste o Savanna para Aplicativos e abra.')),
 (('Why WebKit and not Chromium?', 'Por que WebKit e não Chromium?'),
  ('WebKit is the engine Apple builds and tunes for the Mac, the same one inside Safari. Savanna is written in Swift on top of it, so it doesn’t carry a copy of Chrome inside. You still get Chrome extensions on macOS 15.4 or later.', 'O WebKit é o motor que a Apple faz e afina para o Mac, o mesmo do Safari. O Savanna é escrito em Swift em cima dele, então não carrega uma cópia do Chrome por dentro. As extensões do Chrome funcionam no macOS 15.4 ou mais recente.')),
 (('Do I need an extension or a subscription for the AI?', 'Preciso de extensão ou assinatura para a IA?'),
  ('No extension. Savanna connects straight to Claude Code or Codex already signed in on your Mac, to Apple Intelligence or to your own API keys. The AI is optional.', 'Nenhuma extensão. O Savanna conecta direto ao Claude Code ou ao Codex que já estão no seu Mac, à Apple Intelligence ou às suas chaves de API. A IA é opcional.')),
 (('Which Macs does it run on?', 'Em quais Macs ele roda?'),
  ('Macs with Apple silicon on macOS 14 or later. Chrome extensions need macOS 15.4 or later.', 'Macs com Apple silicon no macOS 14 ou mais recente. As extensões do Chrome pedem o macOS 15.4 ou mais recente.')),
 (('Can I bring my bookmarks?', 'Consigo trazer meus favoritos?'),
  ('Yes. Savanna imports bookmarks from Safari, Chrome, Arc, Brave, Edge and Vivaldi, into the profile you choose.', 'Sim. O Savanna importa os favoritos do Safari, Chrome, Arc, Brave, Edge e Vivaldi, para o perfil que você escolher.')),
 (('Where does my data live?', 'Onde ficam os meus dados?'),
  ('On your Mac. Each profile keeps its own cookies and logins apart, and passwords go to the Keychain.', 'No seu Mac. Cada perfil guarda os próprios cookies e logins, e as senhas vão para o Chaveiro.')),
 (('Does Savanna update itself?', 'O Savanna se atualiza sozinho?'),
  ('Yes. New versions arrive on their own, and your profiles, tabs and logins stay where they are.', 'Sim. As versões novas chegam sozinhas, e os seus perfis, abas e logins continuam onde estão.')),
]

T = {
 'en': dict(lang='en', title='Savanna Browser, the Mac Browser for People Who Live With AI', desc='Savanna is a light Mac browser for people who live with AI. Built on Safari’s WebKit, with profiles, Chrome extensions, Meet notes and your own AI. Free in beta.',
   other=('pt/', 'pt-BR', 'Português'), docs='Docs', features='Features', faqn='FAQ', dl='Download', main='Download for Mac',
   h1='The Mac Browser for People Who Live With AI', sub='Savanna runs on Safari’s engine, opens your Chrome extensions and keeps Claude or Codex next to every page.',
   req='Free in beta · macOS 14 or later · Apple silicon', sound='Watch With Sound', filmalt='Savanna Browser feature film',
   works='Works with what you already use', why='Why Savanna', mixT='Chrome’s Habits on Safari’s Engine',
   mixS='Arc and Dia keep adding features. Savanna has the profiles, extensions and AI you use every day, and very little beyond that.',
   asksT='Set Up by Asking', done='Done. Two profiles, your Chrome bookmarks in Work and 9 features turned off.', asksS='Tell the AI how you work. It creates the profiles, brings your bookmarks and turns off what you don’t use.',
   stepsT='Up and Running in a Minute', faq='Questions', end='Ready for a Calmer Browser?', endS='Free while in beta. Updates itself.',
   theme='Light or Dark Theme', tag='The Mac browser for people who live with AI.',
   credit='Screens taken from Savanna Browser running on a Mac. Pages shown: apple.com and a Wikipedia article, CC BY-SA 4.0.',
   ogalt='Savanna Browser icon next to its window on a Mac', p=''),
 'pt': dict(lang='pt-BR', title='Savanna Browser, o Navegador de Mac para Quem Vive com IA', desc='O Savanna é um navegador leve para Mac, para quem vive com IA. Feito sobre o WebKit do Safari, com perfis, extensões do Chrome, notas do Meet e a sua IA. Grátis no beta.',
   other=('../', 'en', 'English'), docs='Documentação', features='Recursos', faqn='Perguntas', dl='Baixar', main='Baixar para Mac',
   h1='O Navegador de Mac para Quem Vive com IA', sub='O Savanna roda no motor do Safari, abre as suas extensões do Chrome e deixa o Claude ou o Codex ao lado de cada página.',
   req='Grátis no beta · macOS 14 ou mais recente · Apple silicon', sound='Ver com Som', filmalt='Filme dos recursos do Savanna Browser',
   works='Funciona com o que você já usa', why='Por Que o Savanna', mixT='Os Hábitos do Chrome no Motor do Safari',
   mixS='O Arc e o Dia não param de ganhar recurso. O Savanna tem os perfis, as extensões e a IA que você usa todo dia, e pouca coisa além disso.',
   asksT='Configurado com um Pedido', done='Pronto. Dois perfis, os favoritos do Chrome no Trabalho e 9 recursos desligados.', asksS='Conte para a IA como você trabalha. Ela cria os perfis, traz os seus favoritos e desliga o que você não usa.',
   stepsT='Pronto em um Minuto', faq='Perguntas', end='Pronto para um Navegador sem Firula?', endS='Grátis no beta. Se atualiza sozinho.',
   theme='Tema Claro ou Escuro', tag='O navegador de Mac para quem vive com IA.',
   credit='Telas do Savanna Browser rodando num Mac, em inglês. Páginas na imagem: apple.com e um artigo da Wikipédia em inglês, CC BY-SA 4.0.',
   ogalt='Ícone do Savanna Browser ao lado da janela dele num Mac', p='../'),
}
VERSION = open(SITE + '/index.html').read().split('<small>Beta ')[1].split('<')[0]

def page(k):
    t = T[k]; i = 0 if k == 'en' else 1; p = t['p']
    tr = lambda x: x if isinstance(x, str) else x[i]
    # O ícone como o macOS 27 desenha: o claro e o escuro, e o CSS mostra o do tema.
    appimg = lambda n, c='': (f'<span class="appimg {c}"><img class="light" src="{p}icon.png" alt="" width="{n}" height="{n}">'
                              f'<img class="dark" src="{p}icon-dark.png?v=3" alt="" width="{n}" height="{n}"></span>')
    cta = f'<div class="cta"><a class="btn main" href="{DMG}">{DL}{t["main"]}</a><small>{t["req"]}</small></div>'

    def block(n, b):
        _, name, h, d, pts = b
        lis = ''.join(f'<li>{icon("check")}{x[i]}</li>' for x in pts)
        return (f'<div class="block{" flip" if n % 2 else ""}"><div class="copy" data-p><h3>{h[i]}</h3><p>{d[i]}</p><ul>{lis}</ul></div>'
                f'{shot(p, name, h[i], k=k)}</div>')

    def chapter(cid):
        c = next(c for c in CHAPTERS if c[0] == cid)
        return f'<div class="chead reveal"><span class="kicker">{icon(c[1])}{c[2][i]}</span><h2>{c[3][i]}</h2></div>'

    blocks = {cid: '\n'.join(block(n, b) for n, b in enumerate(x for x in BLOCKS if x[0] == cid)) for cid, *_ in CHAPTERS}
    tabs = ''.join(f'<a class="tab" href="#{c}" aria-label="{n[i]}">{icon(ic)}<span>{n[i]}</span></a>' for c, ic, n, _ in CHAPTERS)
    def app_icon(f, ic):
        if f and os.path.exists(f'{SITE}/apps/{f}.png'):
            return f'<img src="{p}apps/{f}.png" alt="" width="56" height="56" loading="lazy">'
        return f'<span class="tile">{icon(ic or "app-window")}</span>'
    works = ''.join(f'<li><span class="ic">{app_icon(f, ic)}<i class="ok">{icon("check")}</i></span>{tr(n)}</li>' for f, ic, n in WORKS)
    privacy = '\n'.join(f'<div class="card reveal">{shot(p, s, h[i], k=k)}<h3>{h[i]}</h3><p>{d[i]}</p></div>' for s, h, d in PRIVACY)
    cells = lambda rows: '\n'.join(f'<div class="cell reveal">{icon(ic)}<h3>{h[i]}</h3><p>{d[i]}</p></div>' for ic, h, d in rows)
    mix = '\n'.join(f'<div class="side" data-p><div class="from">{"".join(app_icon(a, None) for a in apps)}</div><h3>{h[i]}</h3><ul>' + ''.join(f'<li>{icon("check")}{x[i]}</li>' for x in pts) + '</ul></div>'
                    for apps, h, pts in MIX)
    asks = ''.join(f'<p class="bubble">{x[i]}</p>' for x in ASKS) + f'<p class="bubble reply">{t["done"]}</p>'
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
<link rel="stylesheet" href="{p}topo.css">
<link rel="stylesheet" href="{p}style.css">
<link rel="stylesheet" href="{p}cenas/cenas.css">
<script src="{p}topo.js" defer></script>
<script src="{p}site.js" defer></script>
<script src="{p}cenas/motor.js" defer></script>
</head>
<body>
{topo(k, p, '', t['other'][0], 'home', VERSION, icon, DL)}
<main>
<section class="hero">
<div class="glow" aria-hidden="true"></div>
{appimg(72, "appicon")}
<h1>{t['h1']}</h1>
<p class="sub">{t['sub']}</p>
{cta}
<div class="film">
<video src="{p}film-{k}.mp4?v=3" poster="{p}film-{k}.jpg?v=3" width="1920" height="1080" muted loop playsinline preload="metadata" aria-label="{t['filmalt']}"><track kind="captions" src="{p}film-{k}.vtt" srclang="{t['lang']}" label="{'Português' if k == 'pt' else 'English'}"></video>
<button class="sound" type="button">{filled('player-play')}<span>{t['sound']}</span></button>
</div>
</section>
<section class="works">
<p>{t['works']}</p>
<div class="marquee"><ul class="track">{works}</ul><ul class="track" aria-hidden="true">{works}</ul></div>
</section>
<section class="mix" id="features">
<div class="chead reveal"><span class="kicker">{icon('feather')}{t['why']}</span><h2>{t['mixT']}</h2><p class="lead">{t['mixS']}</p></div>
<div class="sides">
{mix}
</div>
</section>
<div class="story">
<nav class="tabs" aria-label="{t['features']}">{tabs}</nav>
<section class="chapter" id="ai">
{chapter('ai')}
{blocks['ai']}
<div class="block flip"><div class="copy" data-p><h3>{t['asksT']}</h3><p>{t['asksS']}</p></div><div class="asks" data-p aria-hidden="true">{asks}</div></div>
</section>
<section class="chapter" id="memory">
{chapter('memory')}
<div class="wide">{shot(p, '10-memoria', CHAPTERS[1][3][i], k=k)}</div>
<div class="grid">
{cells(MEMORY)}
</div>
</section>
<section class="chapter" id="day">
{chapter('day')}
{blocks['day']}
<div class="grid">
{cells(DAY)}
</div>
</section>
<section class="chapter" id="profiles">
{chapter('profiles')}
{blocks['profiles']}
</section>
<section class="chapter" id="privacy">
{chapter('privacy')}
<div class="pair">
{privacy}
</div>
</section>
</div>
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
<div class="glow end-glow" aria-hidden="true"></div>
{appimg(112)}
<h2>{t['end']}</h2>
<p class="sub">{t['endS']}</p>
{cta}
</section>
</main>
<footer>
<div class="fbrand">{appimg(28)}<b>Savanna</b><span>{t['tag']}</span></div>
<nav><a href="{DMG}">{t['dl']}</a><a href="docs/">{t['docs']}</a><a href="#faq">{t['faqn']}</a><a href="{t['other'][0]}" hreflang="{t['other'][1]}" lang="{t['other'][1]}">{t['other'][2]}</a></nav>
<p class="credit">{t['credit']}</p>
</footer>
</body>
</html>
'''

def pagina404():
    """404.html: o GitHub Pages mostra em qualquer endereço que não existe, então os caminhos saem todos da raiz."""
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<title>Page Not Found | Savanna Browser</title>
<link rel="icon" href="/favicon.ico?v=3" sizes="32x32">
<link rel="icon" href="/icon-192.png?v=3" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="/apple-touch-icon.png?v=3">
<script>(function(){{var r=document.documentElement,m;try{{m=localStorage.getItem('kite-theme')}}catch(e){{}}if(m)r.dataset.theme=m}})()</script>
<link rel="stylesheet" href="/topo.css">
<link rel="stylesheet" href="/style.css">
<script src="/topo.js" defer></script>
</head>
<body>
{topo('en', '/', '/', '/pt/', '404', VERSION, icon, DL)}
<main class="lost">
<h1 id="t">This Page Doesn’t Exist</h1>
<p class="sub" id="s">The address may have changed.</p>
<a class="btn" id="b" href="/">Go to the Home Page</a>
</main>
<script>if(location.pathname.startsWith('/pt/')){{document.documentElement.lang='pt-BR';document.title='Página Não Encontrada | Savanna Browser';t.textContent='Esta Página Não Existe';s.textContent='O endereço pode ter mudado.';b.textContent='Ir para a Página Inicial';b.href='/pt/'}}</script>
</body>
</html>
'''

# Tudo é montado antes de gravar: um erro no meio não pode deixar um arquivo vazio.
saida = {'404.html': pagina404(), 'index.html': page('en'), 'pt/index.html': page('pt')}
for nome in ROTEIROS:
    for k in ('en', 'pt'):
        saida[f'cenas/{nome}.{k}.html'] = pagina_cena(nome, k)
for caminho, texto in saida.items():
    open(os.path.join(SITE, caminho), 'w').write(texto)
print('ok', VERSION)
