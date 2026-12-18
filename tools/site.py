# Gera index.html (en) e pt/index.html do site de download a partir de um modelo só.
# O Kite que aparece dentro do MacBook é desenhado pelo demo.js, com os textos e ícones que vão no JSON da página.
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

# Ícones que o demo.js usa para desenhar o app.
DEMO_ICONS = {n: icon(n) for n in [
    'layout-sidebar', 'chevron-left', 'chevron-right', 'refresh', 'list-details', 'sparkles', 'lock', 'shield-check', 'star',
    'plus', 'x', 'chevron-up', 'fingerprint', 'arrow-up', 'microphone', 'paperclip', 'zzz', 'cpu', 'moon', 'zoom-in',
    'player-track-next', 'player-track-prev', 'notes', 'checkbox', 'folder-plus', 'user', 'video', 'calendar-event']}
DEMO_ICONS.update({'folder': filled('folder'), 'folder-open': filled('folder-open'), 'pause': filled('player-pause'),
    'check': filled('circle-check')})

# Cada cena do tour: ícone, nome, frase curta. A ordem é a do autoplay.
TOUR = [
 ('profiles', 'user-circle', ('Separate Profiles', 'Perfis Separados'),
  ('Each one with its own tabs, logins and color. Switch with one click.', 'Cada um com suas abas, logins e cor. Troque com um clique.')),
 ('ai', 'sparkles', ('AI With Your Own Account', 'IA com a Sua Conta'),
  ('Claude Code and Codex next to the page, with the subscription you already have.', 'Claude Code e Codex ao lado da página, com a assinatura que você já tem.')),
 ('groups', 'folders', ('Tab Groups', 'Grupos de Abas'),
  ('Folders and subfolders for your tabs, or let the AI sort them for you.', 'Pastas e subpastas para as abas, ou deixe a IA arrumar para você.')),
 ('memory', 'cpu', ('Light on Memory', 'Leve na Memória'),
  ('Idle tabs hibernate and give memory back to your Mac.', 'Abas paradas hibernam e devolvem a memória para o Mac.')),
 ('meet', 'microphone', ('Meet Notes', 'Notas do Meet'),
  ('Minutes and tasks from captions or from transcription on your Mac.', 'Ata e tarefas a partir das legendas ou da transcrição no Mac.')),
 ('dark', 'moon', ('Dark Mode for Every Site', 'Modo Escuro em Todo Site'),
  ('Even the sites that never had one, set per site.', 'Até nos sites que nunca tiveram, ajustado por site.')),
 ('block', 'shield-check', ('Ad and Tracker Blocking', 'Bloqueio de Anúncios'),
  ('Built in, with options for each site.', 'Já vem pronto, com opções para cada site.')),
 ('music', 'music', ('Music Player', 'Player de Música'),
  ('A pill in the top bar for your tabs, Spotify and Music.', 'Uma pílula na barra do topo para as abas, o Spotify e o Music.')),
 ('private', 'fingerprint', ('Touch ID for Private Windows', 'Touch ID nas Janelas Privadas'),
  ('Nothing saved, and locked when you step away.', 'Nada fica salvo, e trancam quando você sai.')),
]

# Cartões numerados do carrossel, cada um com uma animação pequena em CSS.
MORE = [
 ('pins', ('Comment on Elements', 'Comentar Elementos'),
  ('Pin numbered notes on any part of a page and send them all to the AI at once.', 'Marque notas numeradas em qualquer parte da página e mande todas para a IA de uma vez.')),
 ('ext', ('Chrome Extensions', 'Extensões do Chrome'),
  ('Install them from the Chrome Web Store and pick the profiles that use each one.', 'Instale pela Chrome Web Store e escolha os perfis que usam cada uma.')),
 ('event', ('Next Event', 'Próximo Evento'),
  ('A countdown to your next meeting, from every account in the macOS Calendar.', 'Uma contagem até a próxima reunião, de todas as contas do Calendário do macOS.')),
 ('vault', ('Vault', 'Cofre'),
  ('An encrypted window for what is yours alone, with a decoy password.', 'Uma janela criptografada só para você, com senha de fachada.')),
 ('pip', ('Picture in Picture', 'Imagem Sobre Imagem'),
  ('Videos float above everything when you leave their tab.', 'Os vídeos flutuam por cima de tudo quando você sai da aba.')),
 ('mcp', ('MCP Server', 'Servidor MCP'),
  ('Claude Code, Codex and Cursor can use the tabs of every profile.', 'Claude Code, Codex e Cursor podem usar as abas de todos os perfis.')),
]

LIGHT = [
 ('brand-swift', ('Native, Not Chromium', 'Nativo, Sem Chromium'),
  ('Written in Swift with WebKit, the same engine as Safari. No Electron, no hidden copy of Chrome.', 'Feito em Swift com o WebKit, o mesmo motor do Safari. Sem Electron e sem um Chrome escondido.')),
 ('feather', ('Off Means Off', 'Desligado É Desligado'),
  ('Every feature can be switched off in Settings, and what you switch off gives its memory back.', 'Todo recurso pode ser desligado nos Ajustes, e o que você desliga devolve a memória.')),
 ('lock-access', ('Yours, on Your Mac', 'Seu, no Seu Mac'),
  ('No account and no Kite server. The AI runs with the subscriptions already signed in on your Mac.', 'Sem conta e sem servidor do Kite. A IA usa as assinaturas que já estão no seu Mac.')),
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

# Conteúdo de mentira que aparece dentro do Kite do MacBook. Sites e nomes inventados.
def tab(t, c, l=None, url=None):
    return {'t': t, 'c': c, 'l': l or t[0], 'u': url}

DEMO = {
 'en': {
  'menu': ['File', 'Edit', 'View', 'History', 'Profiles', 'Window', 'Help'],
  'pinned': 'Pinned', 'groupsL': 'Groups', 'newTab': 'New Tab', 'private': 'Private Window',
  'profiles': [
   {'name': 'Work', 'color': '#4b8cf5',
    'pinned': [tab('Mail', '#3d7be0'), tab('Calendar', '#e0533d')],
    'groups': [{'name': 'Design', 'tabs': [tab('Learning to Fly a Kite', '#2aa7a1', 'K', 'kites.example/learn'), tab('Color Palettes', '#e08a2a')]},
               {'name': 'Clients', 'tabs': [tab('Roadmap Q1', '#7a5ce0')]}],
    'tabs': [tab('Weekly Sync', '#1f9d55', 'W', 'meet.google.com/kte-sync')], 'sel': 'Learning to Fly a Kite'},
   {'name': 'Home', 'color': '#f0883e',
    'pinned': [tab('Recipes', '#e0533d')],
    'groups': [{'name': 'Trip to Lisbon', 'tabs': [tab('Flights', '#3d7be0'), tab('Tram 28 Guide', '#e0a82a', 'T', 'lisbon.example/tram-28')]}],
    'tabs': [tab('Garden Notes', '#2aa760'), tab('Radio Mar', '#d0408a', 'R', 'radio.example')], 'sel': 'Tram 28 Guide'},
   {'name': 'Studio', 'color': '#9a6cf0',
    'pinned': [tab('Moodboard', '#d0408a')],
    'groups': [{'name': 'New Album', 'tabs': [tab('Lyrics Draft', '#7a5ce0'), tab('Mixing Notes', '#2a8fe0', 'M', 'notes.example/mix')]}],
    'tabs': [tab('Synth Patches', '#e08a2a')], 'sel': 'Mixing Notes'},
  ],
  'pages': {
   'kites.example/learn': {'kicker': 'Guide', 'h': 'Learning to Fly a Kite', 'p': [
     'Pick a day with a steady breeze, between 8 and 25 km/h. Too little wind and the kite sinks, too much and it pulls hard.',
     'Stand with your back to the wind, hold the kite up and let the line out slowly as it climbs.',
     'Once it is up, small tugs keep it steady. Walk backwards if the wind drops for a moment.']},
   'lisbon.example/tram-28': {'kicker': 'Travel', 'h': 'Riding Tram 28 in Lisbon', 'p': [
     'The yellow tram climbs from Martim Moniz through Graça and Alfama, with the river showing up between the roofs.',
     'Go early in the morning to get a window seat, and keep your ticket until the last stop.']},
   'notes.example/mix': {'kicker': 'Studio', 'h': 'Mixing Notes, Track 4', 'p': [
     'Bring the vocals forward in the second chorus and leave a little more room for the bass.',
     'Try a shorter reverb on the snare, and automate the pad so it opens slowly into the bridge.']},
  },
  'ai': {'name': 'Claude', 'model': 'Opus · Medium', 'q': 'Summarize this page in three points', 'ph': 'Ask anything', 'usePage': 'Use Page',
         'a': ['Wait for a steady breeze, between 8 and 25 km/h.', 'Launch with your back to the wind and let the line out slowly.', 'Small tugs keep it up, walk back if the wind drops.']},
  'organize': 'Organize Tabs', 'organizing': 'Sorting tabs into folders',
  'loose': [tab('Learning to Fly a Kite', '#2aa7a1', 'K'), tab('Roadmap Q1', '#7a5ce0'), tab('Weekly Sync', '#1f9d55'),
            tab('Color Palettes', '#e08a2a'), tab('Invoice March', '#3d7be0', 'I'), tab('Type Specimens', '#d0408a')],
  'sorted': [{'name': 'Design', 'tabs': [0, 3, 5]}, {'name': 'Clients', 'tabs': [1, 4]}, {'name': 'Meetings', 'tabs': [2]}],
  'memory': 'Memory', 'hibernated': 'tabs hibernated',
  'meet': {'title': 'Weekly Sync', 'people': [['Ana', '#e08a2a'], ['Bruno', '#3d7be0'], ['Clara', '#9a6cf0'], ['You', '#1f9d55']],
           'cap': [['Ana', 'Let\'s ship the new onboarding on Thursday.'], ['Bruno', 'I can review the copy tomorrow morning.'], ['Clara', 'And I will send the final icons by Wednesday.']],
           'notes': 'Meet Notes', 'sum': 'Summary', 'sumT': 'The new onboarding ships on Thursday, after the copy review and the final icons.',
           'tasks': 'Tasks', 'todo': ['Bruno reviews the copy', 'Clara sends the icons', 'Ship on Thursday']},
  'site': {'zoom': 'Zoom', 'dark': 'Dark Mode', 'ads': 'Block Ads', 'title': 'kites.example'},
  'ad': 'Ad', 'blocked': 'blocked',
  'song': 'Paper Kites', 'artist': 'Open Sky', 'src': 'radio.example',
  'locked': 'Private Window Locked', 'unlock': 'Touch ID to Unlock', 'privTab': 'Gift Ideas',
 },
 'pt': {
  'menu': ['Arquivo', 'Editar', 'Visualizar', 'Histórico', 'Perfis', 'Janela', 'Ajuda'],
  'pinned': 'Fixadas', 'groupsL': 'Grupos', 'newTab': 'Nova Aba', 'private': 'Janela Privada',
  'profiles': [
   {'name': 'Trabalho', 'color': '#4b8cf5',
    'pinned': [tab('E-mail', '#3d7be0'), tab('Agenda', '#e0533d')],
    'groups': [{'name': 'Design', 'tabs': [tab('Como Soltar Pipa', '#2aa7a1', 'P', 'pipas.example/aprender'), tab('Paletas de Cor', '#e08a2a')]},
               {'name': 'Clientes', 'tabs': [tab('Roadmap T1', '#7a5ce0')]}],
    'tabs': [tab('Reunião Semanal', '#1f9d55', 'R', 'meet.google.com/kte-sync')], 'sel': 'Como Soltar Pipa'},
   {'name': 'Casa', 'color': '#f0883e',
    'pinned': [tab('Receitas', '#e0533d')],
    'groups': [{'name': 'Viagem a Lisboa', 'tabs': [tab('Passagens', '#3d7be0'), tab('Guia do Elétrico 28', '#e0a82a', 'E', 'lisboa.example/eletrico-28')]}],
    'tabs': [tab('Notas da Horta', '#2aa760'), tab('Rádio Mar', '#d0408a', 'R', 'radio.example')], 'sel': 'Guia do Elétrico 28'},
   {'name': 'Estúdio', 'color': '#9a6cf0',
    'pinned': [tab('Moodboard', '#d0408a')],
    'groups': [{'name': 'Disco Novo', 'tabs': [tab('Rascunho das Letras', '#7a5ce0'), tab('Notas da Mixagem', '#2a8fe0', 'M', 'notas.example/mix')]}],
    'tabs': [tab('Timbres do Synth', '#e08a2a')], 'sel': 'Notas da Mixagem'},
  ],
  'pages': {
   'pipas.example/aprender': {'kicker': 'Guia', 'h': 'Como Soltar Pipa', 'p': [
     'Escolha um dia com vento constante, entre 8 e 25 km/h. Com pouco vento a pipa cai, e com muito ela puxa forte.',
     'Fique de costas para o vento, segure a pipa no alto e solte a linha devagar enquanto ela sobe.',
     'Lá em cima, puxadas curtas deixam ela firme. Ande para trás se o vento parar por um instante.']},
   'lisboa.example/eletrico-28': {'kicker': 'Viagem', 'h': 'O Elétrico 28 em Lisboa', 'p': [
     'O bonde amarelo sobe do Martim Moniz pela Graça e pela Alfama, com o rio aparecendo entre os telhados.',
     'Vá cedo para pegar a janela, e guarde o bilhete até a última parada.']},
   'notas.example/mix': {'kicker': 'Estúdio', 'h': 'Notas da Mixagem, Faixa 4', 'p': [
     'Traga a voz para a frente no segundo refrão e deixe um pouco mais de espaço para o baixo.',
     'Teste um reverb mais curto na caixa e automatize o pad para abrir devagar na ponte.']},
  },
  'ai': {'name': 'Claude', 'model': 'Opus · Médio', 'q': 'Resuma esta página em três pontos', 'ph': 'Pergunte qualquer coisa', 'usePage': 'Usar Página',
         'a': ['Espere um vento constante, entre 8 e 25 km/h.', 'Solte de costas para o vento, com a linha saindo devagar.', 'Puxadas curtas mantêm a pipa no alto.']},
  'organize': 'Organizar Abas', 'organizing': 'Arrumando as abas em pastas',
  'loose': [tab('Como Soltar Pipa', '#2aa7a1', 'P'), tab('Roadmap T1', '#7a5ce0'), tab('Reunião Semanal', '#1f9d55'),
            tab('Paletas de Cor', '#e08a2a'), tab('Fatura de Março', '#3d7be0', 'F'), tab('Tipografias', '#d0408a')],
  'sorted': [{'name': 'Design', 'tabs': [0, 3, 5]}, {'name': 'Clientes', 'tabs': [1, 4]}, {'name': 'Reuniões', 'tabs': [2]}],
  'memory': 'Memória', 'hibernated': 'abas hibernando',
  'meet': {'title': 'Reunião Semanal', 'people': [['Ana', '#e08a2a'], ['Bruno', '#3d7be0'], ['Clara', '#9a6cf0'], ['Você', '#1f9d55']],
           'cap': [['Ana', 'Vamos lançar o onboarding novo na quinta.'], ['Bruno', 'Eu reviso os textos amanhã cedo.'], ['Clara', 'E eu mando os ícones finais até quarta.']],
           'notes': 'Notas do Meet', 'sum': 'Resumo', 'sumT': 'O onboarding novo sai na quinta, depois da revisão dos textos e dos ícones finais.',
           'tasks': 'Tarefas', 'todo': ['Bruno revisa os textos', 'Clara manda os ícones', 'Lançar na quinta']},
  'site': {'zoom': 'Zoom', 'dark': 'Modo Escuro', 'ads': 'Bloquear Anúncios', 'title': 'pipas.example'},
  'ad': 'Anúncio', 'blocked': 'bloqueados',
  'song': 'Pipas de Papel', 'artist': 'Céu Aberto', 'src': 'radio.example',
  'locked': 'Janela Privada Trancada', 'unlock': 'Touch ID para Abrir', 'privTab': 'Ideias de Presente',
 },
}

T = {
 'en': dict(lang='en', title='Kite, a Web Browser for Mac', desc='A light native web browser for Mac, with separate profiles, AI with your own account, Meet notes and much more.',
   other=('pt/', 'pt-BR', 'Português'), dl='Download', h1='The Light Web Browser for <span>Your <mark>Mac</mark></span>', main='Download for Mac',
   sub='Native, fast and calm. Profiles that keep to themselves, and your own AI right next to the page.',
   req='macOS 14 or later, Apple silicon. No account required.', alt='Kite on a MacBook, showing its features one by one',
   tour='Kite features', pause='Pause', play='Play',
   moreT='More Ways to Make It Yours', prev='Previous', next='Next',
   lightT='Built to Stay Light', film='See Kite in Motion', filmalt='Kite feature film', faq='Questions', more='Everything in Kite',
   end='Ready to Fly?',
   credit='Everything shown on the MacBook is a live animation made for this page.', p=''),
 'pt': dict(lang='pt-BR', title='Kite, um Navegador para Mac', desc='Um navegador nativo e leve para Mac, com perfis separados, IA com a sua conta, notas do Meet e muito mais.',
   other=('../', 'en', 'English'), dl='Baixar', h1='O Navegador Leve para <span>o Seu <mark>Mac</mark></span>', main='Baixar para Mac',
   sub='Nativo, rápido e tranquilo. Perfis que não se misturam, e a sua IA bem ao lado da página.',
   req='macOS 14 ou mais recente, com Apple silicon. Não precisa de conta.', alt='O Kite num MacBook, mostrando os recursos um a um',
   tour='Recursos do Kite', pause='Pausar', play='Continuar',
   moreT='Mais Jeitos de Usar o Kite', prev='Anterior', next='Próximo',
   lightT='Feito para Continuar Leve', film='Veja o Kite em Movimento', filmalt='Filme dos recursos do Kite', faq='Perguntas', more='Tudo no Kite',
   end='Pronto para Voar?',
   credit='Tudo o que aparece no MacBook é uma animação feita para esta página.', p='../'),
}
VERSION = open(SITE + '/index.html').read().split('<small>Beta ')[1].split('<')[0]

# Animações pequenas dos cartões numerados. Só HTML, o movimento está no style.css.
def mini(kind, i):
    if kind == 'pins':
        return ('<div class="m-page"><i class="m-l w80"></i><i class="m-l w60"></i><div class="m-img"></div><i class="m-l w70"></i><i class="m-l w40"></i>'
                '<b class="m-pin p1">1</b><b class="m-pin p2">2</b><b class="m-pin p3">3</b><div class="m-send">' + icon('arrow-up') + '</div></div>')
    if kind == 'ext':
        return ('<div class="m-bar"><i class="m-addr"></i><span class="m-slot s1"></span><span class="m-slot s2"></span><span class="m-slot s3"></span></div>'
                '<div class="m-ext e1">' + icon('puzzle') + '</div><div class="m-ext e2">' + icon('palette') + '</div><div class="m-ext e3">' + icon('language') + '</div>')
    if kind == 'event':
        ev = ('Design Review', 'in 4 min') if i == 0 else ('Revisão de Design', 'em 4 min')
        return ('<div class="m-event"><svg class="m-ring" viewBox="0 0 40 40"><circle cx="20" cy="20" r="16"/><circle class="m-run" cx="20" cy="20" r="16"/></svg>'
                f'<div><b>{ev[0]}</b><small>{ev[1]}</small></div>{icon("video")}</div>')
    if kind == 'vault':
        return ('<div class="m-vault"><div class="m-lock">' + icon('lock-password') + '</div><div class="m-dots">' + '<i></i>' * 6 + '</div></div>')
    if kind == 'pip':
        return '<div class="m-win"><i class="m-l w60"></i><i class="m-l w80"></i><i class="m-l w50"></i></div><div class="m-video">' + icon('player-play') + '</div>'
    if kind == 'mcp':
        lines = ['$ claude', '› kite_list_tabs', '  12 tabs, 3 profiles', '› kite_read_page', '  ok'] if i == 0 else ['$ claude', '› kite_list_tabs', '  12 abas, 3 perfis', '› kite_read_page', '  ok']
        return '<div class="m-term">' + ''.join(f'<span style="--d:{n}">{html.escape(s)}</span>' for n, s in enumerate(lines)) + '</div>'

def page(k):
    t = T[k]; i = 0 if k == 'en' else 1; p = t['p']
    cta = f'<div class="cta"><a class="btn main" href="{p}Kite.zip" download>{DL}{t["main"]}</a><small>{t["req"]}</small></div>'
    chips = '\n'.join(
        f'<button class="chip" type="button" role="tab" title="{name[i]}" data-scene="{s}" aria-selected="{"true" if n == 0 else "false"}">{icon(ic)}<span>{name[i]}</span><i class="bar"></i></button>'
        for n, (s, ic, name, d) in enumerate(TOUR))
    caps = '\n'.join(f'<div class="cap" data-scene="{s}"{"" if n == 0 else " hidden"}><h2>{name[i]}</h2><p>{d[i]}</p></div>' for n, (s, ic, name, d) in enumerate(TOUR))
    cards = '\n'.join(
        f'<article class="card" data-kind="{kd}"><div class="mini mini-{kd}" aria-hidden="true">{mini(kd, i)}</div><span class="num">{n + 1:02d}</span><h3>{name[i]}</h3><p>{d[i]}</p></article>'
        for n, (kd, name, d) in enumerate(MORE))
    light = '\n'.join(f'<div class="lt">{icon(ic)}<h3>{name[i]}</h3><p>{d[i]}</p></div>' for ic, name, d in LIGHT)
    faq = '\n'.join(f'<details><summary>{q[i]}{icon("plus")}</summary><p>{a[i]}</p></details>' for q, a in FAQ)
    groups = '\n'.join(
        f'<div class="group"><h3>{icon(n)}{(en, pt)[i]}</h3><div class="chips">' + ''.join(f'<span>{html.escape(x[i], quote=False)}</span>' for x in items) + '</div></div>'
        for n, en, pt, items in GROUPS)
    img = 'app-en.jpg' if k == 'en' else 'app-pt.jpg'
    demo = dict(DEMO[k], icons=DEMO_ICONS, icon=p + 'icon.png', scenes=[s for s, *_ in TOUR], pause=t['pause'], play=t['play'])
    data = json.dumps(demo, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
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
<div class="lid"><div class="screen"><div class="notch"></div><div class="stage"><img class="still" src="{p}{img}" alt=""></div></div></div>
<div class="base"><i></i></div>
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
