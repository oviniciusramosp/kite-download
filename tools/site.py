# Gera index.html (en) e pt/index.html do site de download a partir de um modelo só.
import re, os, sys, html
ICD = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'filme/node_modules/@tabler/icons/icons/outline/')
SITE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
def icon(n):
    s = open(ICD + n + '.svg').read()
    paths = re.findall(r'<path d="([^"]+)"', s)
    return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="' + ''.join(paths) + '"/></svg>'

DL = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 17v2a2 2 0 0 0 2 2h12a2 2 0 0 0 2 -2v-2M7 11l5 5l5 -5M12 4l0 12"/></svg>'

HIGHLIGHTS = [
 ('user-circle', 'Separate Profiles', 'Perfis Separados', 'Each one with its own tabs, logins and color.', 'Cada um com suas abas, logins e cor.'),
 ('sparkles', 'AI With Your Own Account', 'IA com a Sua Conta', 'Claude Code and Codex next to the page, with the subscription you already have.', 'Claude Code e Codex ao lado da página, com a assinatura que você já tem.'),
 ('cpu', 'Light on Memory', 'Leve na Memória', 'Idle tabs hibernate, and what you switch off uses nothing.', 'Abas paradas hibernam, e o que você desliga não gasta nada.'),
 ('microphone', 'Meet Notes', 'Notas do Meet', 'Minutes and tasks from captions or from transcription on your Mac.', 'Ata e tarefas a partir das legendas ou da transcrição no Mac.'),
 ('lock-password', 'Vault', 'Cofre', 'An encrypted private window, with a decoy password.', 'Uma janela privada criptografada, com senha de fachada.'),
 ('puzzle', 'Chrome Extensions', 'Extensões do Chrome', 'Install them from the Chrome Web Store and pick the profiles.', 'Instale pela Chrome Web Store e escolha os perfis.'),
 ('moon', 'Dark Mode for Every Site', 'Modo Escuro em Todo Site', 'Even the sites that never had one, set per site.', 'Até nos sites que nunca tiveram, ajustado por site.'),
 ('music', 'Music Player', 'Player de Música', 'A pill in the top bar for your tabs, Spotify and Music.', 'Uma pílula na barra do topo para as abas, o Spotify e o Music.'),
 ('shield-check', 'Ad and Tracker Blocking', 'Bloqueio de Anúncios e Rastreadores', 'Built in, with options for each site.', 'Já vem pronto, com opções para cada site.'),
 ('fingerprint', 'Private Windows With Touch ID', 'Janelas Privadas com Touch ID', 'Nothing saved, and locked when you step away.', 'Nada fica salvo, e trancam quando você sai.'),
 ('folders', 'Tab Groups and Subgroups', 'Grupos e Subgrupos de Abas', 'Or let the AI sort your tabs into folders.', 'Ou deixe a IA arrumar as abas em pastas.'),
 ('star', 'Bookmarks by Profile', 'Favoritos por Perfil', 'With a bookmarks bar, a manager and import from other browsers.', 'Com barra de favoritos, gerenciador e importação de outros navegadores.'),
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
   other=('pt/', 'pt-BR', 'Português'), docs='Docs', dl='Download', h1='The Light Web Browser for <span>Your <mark>Mac</mark></span>', main='Download for Mac',
   req='macOS 14 or later, Apple silicon. No account required.', alt='Kite window with tab groups in the sidebar, the address bar and an open web page',
   film='See Kite in Motion', filmalt='Kite feature film', more='Everything in Kite', credit='Page in the preview: <a href="https://en.wikipedia.org/wiki/Kite">Kite, on Wikipedia</a>, CC BY-SA 4.0.', p=''),
 'pt': dict(lang='pt-BR', title='Kite, um Navegador para Mac', desc='Um navegador nativo e leve para Mac, com perfis separados, IA com a sua conta, notas do Meet e muito mais.',
   other=('../', 'en', 'English'), docs='Documentação', dl='Baixar', h1='O Navegador Leve para <span>o Seu <mark>Mac</mark></span>', main='Baixar para Mac',
   req='macOS 14 ou mais recente, com Apple silicon. Não precisa de conta.', alt='Janela do Kite com grupos de abas na barra lateral, a barra de endereço e uma página aberta',
   film='Veja o Kite em Movimento', filmalt='Filme dos recursos do Kite', more='Tudo no Kite', credit='Página na imagem: <a href="https://pt.wikipedia.org/wiki/Pipa_(brinquedo)">Pipa, na Wikipédia</a>, CC BY-SA 4.0.', p='../'),
}
VERSION = open(SITE + '/index.html').read().split('<small>Beta ')[1].split('<')[0]

def page(k):
    t = T[k]; i = 0 if k == 'en' else 1; p = t['p']
    cta = f'<div class="cta"><a class="btn main" href="{p}Kite.zip" download>{DL}{t["main"]}</a><small>{t["req"]}</small></div>'
    hl = '\n'.join(f'<li>{icon(n)}<h2>{(en, pt)[i]}</h2><p>{(den, dpt)[i]}</p></li>' for n, en, pt, den, dpt in HIGHLIGHTS)
    groups = '\n'.join(
        f'<div class="group"><h3>{icon(n)}{(en, pt)[i]}</h3><div class="chips">' + ''.join(f'<span>{html.escape(x[i], quote=False)}</span>' for x in items) + '</div></div>'
        for n, en, pt, items in GROUPS)
    img = 'app-en.jpg' if k == 'en' else 'app-pt.jpg'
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
</head>
<body>
<header>
<div class="brand"><img src="{p}icon.png" alt="">Kite <small>Beta {VERSION}</small></div>
<nav><a class="btn" href="docs/">{t['docs']}</a><a class="btn" href="{t['other'][0]}" hreflang="{t['other'][1]}" lang="{t['other'][1]}">{t['other'][2]}</a><a class="btn quiet dl" href="{p}Kite.zip" download>{DL}{t['dl']}</a></nav>
</header>
<main>
<section class="hero">
<h1>{t['h1']}</h1>
{cta}
</section>
<div class="show"><img src="{p}{img}" width="2240" height="1400" alt="{t['alt']}"></div>
<ul class="hl">
{hl}
</ul>
<section class="film">
<h2 class="title">{t['film']}</h2>
<video src="{p}film-{k}.mp4" poster="{p}film-{k}.jpg" width="1920" height="1080" controls playsinline preload="none" aria-label="{t['filmalt']}"></video>
</section>
<section class="all">
<h2 class="title">{t['more']}</h2>
{groups}
</section>
{cta}
</main>
<footer><p>{t['credit']}</p><div class="word" aria-hidden="true">Kite</div></footer>
</body>
</html>
'''

open(SITE + '/index.html', 'w').write(page('en'))
open(SITE + '/pt/index.html', 'w').write(page('pt'))
print('ok', VERSION)
