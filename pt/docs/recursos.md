# Recursos que Você Liga e Desliga

> Cada recurso, o que ele faz e o que muda quando está desligado

Tudo o que dá para ligar e desligar em **Ajustes › Recursos**, na ordem dos grupos de lá. Desligado, o recurso não carrega nada e devolve a memória que usava. Quase todos começam ligados.

## Memória

- **Limite de Memória**: Mede o Savanna a cada minuto e hiberna as abas paradas quando passa da memória máxima. Desligado: Nada é medido, e as abas hibernam só pelo tempo parada e pelo número de abas.
- **Abas em Segundo Plano**: Aba aberta com ⌘ já carrega por trás. Desligado: Aba aberta com ⌘ carrega só quando você vai até ela.
- **Abas com Problema**: Marca a aba que pesa ou fica sondando o Mac. Desligado: Nenhuma aba é medida e nenhum script entra nas páginas.
- **Podar Comentários do YouTube**: Com o YouTube acima de 800 MB, tira os comentários que você já rolou quando volta para o vídeo, e os próximos continuam carregando. Desligado: Os comentários rolados ficam na página até você sair do vídeo. Precisa de **Abas com Problema**.
- **Soltar Listas Escondidas do YouTube**: Com o YouTube acima de 800 MB, solta o Início e as outras listas que ficaram escondidas atrás do vídeo, e elas voltam inteiras quando você volta. Desligado: O Início e as outras listas ficam inteiros na memória atrás do vídeo. Precisa de **Abas com Problema**.
- **Limpeza de Memória das Páginas**: Aba acima de 800 MB faz o WebKit recolher o lixo do JavaScript e soltar os caches que ele refaz sozinho, sem recarregar. Desligado: O WebKit limpa só quando o macOS pede memória. Precisa de **Abas com Problema**.

## Navegação

- **Ícones dos Sites**: O ícone de cada site nas abas. Desligado: Abas com o globo, sem baixar ícones.
- **Bloqueio de Anúncios**: Anúncios e rastreadores de outros sites. Desligado: As regras saem da memória e dos sites.
- **Favoritos**: Pastas com ícone e cor, de um perfil ou de todos. Desligado: Sem estrela nem lista, e os favoritos continuam no disco.
- **Prévia dos Favoritos**: Em Gerenciar Favoritos, uma foto pequena do site escolhido, aberto escondido e sem os dados do perfil. Desligado: A coluna de prévia mostra só o nome e o endereço, sem abrir o site. Precisa de **Favoritos**.
- **Histórico**: Anota as páginas que você abre, por perfil, para o card de Histórico da aba nova. Janela privada não entra. Desligado: Nada novo é anotado, e o que já foi anotado fica no disco.
- **Ler Depois**: Guarda a página numa lista de cada perfil e fecha a aba, com os vídeos à parte para assistir em sequência. Desligado: Sem botão nem atalho, e a lista fica guardada para quando voltar a ligar. [Saiba mais](https://savannabrowser.com/pt/docs/ler-depois.md)
- **Gerenciador de Downloads**: Lista com pausa, histórico e pasta por perfil. Desligado: Baixa em Downloads e mostra no Finder, sem lista.
- **Contador de Não Lidos**: Número de mensagens novas na aba e na pasta, pelo título do site e pelos avisos dele. Desligado: Sem número nas abas, e o título aparece como o site escreveu.
- **Abas Repetidas**: Selo na aba aberta de novo com o mesmo endereço, que fecha a cópia antiga com um clique. Desligado: Sem selo nas abas abertas duas vezes. O Organizar Abas continua fechando as repetidas.
- **Notificações dos Sites**: Avisos dos sites na Central de Notificações, enquanto a aba está aberta. Desligado: Os sites não avisam, e nenhum script entra nas páginas.
- **Modo Escuro nos Sites**: Escurece os sites escolhidos na lua do endereço, ou todos, com o Mac claro ou escuro. Desligado: Sem lua e sem script nas páginas, e a lista de sites fica guardada.
- **Traduzir Páginas**: Botão no endereço traduz a página de outro idioma no próprio Mac, sem IA e sem mandar o texto para fora, como no Safari. Desligado: Sem botão e sem script nas páginas, e as páginas traduzidas voltam ao original.
- **Leitor de Markdown**: Arquivos .md abrem formatados, com tabelas, tarefas, código, fórmulas e diagramas. Desligado: Arquivos .md aparecem como texto puro.
- **Modo Leitura**: Botão no endereço das páginas com artigo, que mostra só o texto, sem anúncios e menus, com tema, fonte e tamanho. Desligado: Sem botão, e nenhum script procura artigos nas páginas.
- **Extensões do Chrome**: Extensões do Chrome nos perfis escolhidos, com botão na barra e permissões por site. Desligado: Nenhuma extensão roda, e elas continuam instaladas para quando voltar a ligar. [Saiba mais](https://savannabrowser.com/pt/docs/extensoes.md)
- **Handoff**: A aba da frente aparece no iPhone e no iPad da mesma conta do iCloud para continuar no Safari. Janela privada não entra. Desligado: Nenhuma aba aparece nos outros aparelhos, e o que vem do Safari do iPhone continua abrindo aqui.
- **Texto ao Vivo nas Imagens**: No clique direito de uma imagem, Selecionar Texto na Imagem deixa copiar o texto dela, pesquisar o que aparece e recortar o objeto, tudo analisado no Mac. Desligado: Some do clique direito das imagens, e nada é analisado.
- **Teste de Velocidade**: Mede download, upload e responsividade da internet com o networkQuality do macOS, com histórico. Desligado: Some do menu, e o histórico fica no disco.
- **Novidades**: Os destaques de cada versão nova aparecem na primeira vez que o Savanna abre. Desligado: Não abre sozinho, e as Novidades continuam no menu Ajuda.
- **Atualização Automática**: Procura uma versão nova ao abrir e uma vez por dia, baixa sozinho e troca o Savanna quando ele fecha. Desligado: Nada é procurado sozinho, e Procurar Atualizações continua no menu Savanna.

## IA

- **Painel de IA**: Conversa sobre a página e as suas pastas. Desligado: Sem botão, conversa e checagem das IAs. [Saiba mais](https://savannabrowser.com/pt/docs/painel-de-ia.md)
- **Botão Flutuante de IA**: Botão sobre a página que cresce quando o mouse chega perto, para conversar com a IA em balões sem abrir o painel. Desligado: Sem botão sobre as páginas, e o painel de IA continua na barra do topo.
- **Ditado por Voz**: Microfone no painel de IA, transcrito no próprio Mac. Desligado: Sem microfone no painel de IA.
- **Anexos na IA**: Imagens, PDFs e arquivos na pergunta, arrastando, colando ou escolhendo. Desligado: Sem clipe no painel, e o que estava no campo sai da memória.
- **Comentar Elementos**: Pins numerados nos elementos da página, cada um com o seu comentário, enviados à IA de uma vez. Desligado: Sem o modo de comentar, e os pins saem das páginas e do painel. [Saiba mais](https://savannabrowser.com/pt/docs/painel-de-ia.md)
- **Modo Desenvolvedor**: Nos comentários, mude o CSS do elemento como no Figma, e o clique direito mostra a árvore de elementos para escolher um filho. Desligado: Os comentários voltam a ser só texto, e o clique direito abre o menu de sempre. Precisa de **Comentar Elementos**. [Saiba mais](https://savannabrowser.com/pt/docs/painel-de-ia.md)
- **IAs Usam o Navegador**: As IAs leem, clicam e preenchem nas páginas e organizam as abas, com seu OK antes de enviar, comprar ou apagar. Desligado: As IAs não clicam, não preenchem e não mexem nas abas.
- **Cursor da IA**: Uma seta na cor de cada IA desliza até onde ela clica, digita e rola, com o nome dela ao lado. Desligado: As IAs agem sem a seta, só com o contorno onde mexeram. Precisa de **IAs Usam o Navegador**.
- **Organizar Abas com IA**: A IA propõe pastas para as abas do perfil, você vê a prévia e aplica com um clique. Desligado: Sem botão nem menu para organizar, e a IA pede o OK no modal simples.
- **Organizar Favoritos com IA**: Em Gerenciar Favoritos, a IA propõe pastas e nomes, e o Savanna acha repetidos e links quebrados, com prévia e Desfazer. Desligado: Sem o botão Organizar com IA em Gerenciar Favoritos.
- **Ajuda na IA**: A IA do painel lê a Central de Ajuda quando a pergunta é sobre o Savanna. Desligado: A IA responde sem os artigos, e a Central de Ajuda continua no menu Ajuda. [Saiba mais](https://savannabrowser.com/pt/docs/central-de-ajuda.md)
- **Consumo das IAs**: Anota os tokens de cada resposta do painel, por perfil. Desligado: Nada é anotado, e o que já foi anotado fica no disco.
- **Conversas Fora do Savanna**: O histórico do painel mostra as conversas do Claude Code e do Codex abertas no Terminal, para continuar no Savanna. Desligado: O histórico mostra só as conversas do Savanna, e as pastas das CLIs não são lidas.
- **Telegram**: Sua conta do Telegram no Savanna, para conversar com bots no painel de IA. Desligado: A TDLib não carrega, e o login fica guardado para quando voltar a ligar. Começa desligado. [Saiba mais](https://savannabrowser.com/pt/docs/telegram.md)

## Privacidade e Senhas

- **Janelas Privadas**: Janela que não guarda nada, com ⇧⌘N. Desligado: Sem ⇧⌘N, e as janelas abertas fecham. [Saiba mais](https://savannabrowser.com/pt/docs/janelas-privadas.md)
- **Touch ID nas Janelas Privadas**: Cobre as janelas privadas quando o Mac bloqueia ou o Savanna fica 1 min em segundo plano. Desligado: As janelas privadas ficam à vista até você fechar. Precisa de **Janelas Privadas**. [Saiba mais](https://savannabrowser.com/pt/docs/janelas-privadas.md)
- **Cofre**: Janela privada que guarda as abas e os logins criptografados, aberta só com senha. Desligado: Sai do menu, e o que está guardado fica no disco, trancado. [Saiba mais](https://savannabrowser.com/pt/docs/cofre.md)
- **Senhas e Passkeys**: Senhas salvas logo abaixo dos campos de login. Desligado: Sem sugestão nos campos e sem script nas páginas de login.
- **Campos Inteligentes**: Reconhece senha, e-mail, telefone e cartão pelo rótulo do campo, para o preenchimento e o teclado acertarem. Desligado: Os campos ficam como o site fez, e nenhum script entra nas páginas.
- **Meus Dados nos Formulários**: Nome, e-mail, telefone e endereço do seu cartão nos Contatos logo abaixo dos campos que os Campos Inteligentes reconhecem. Desligado: Sem sugestão nos formulários, e os Contatos não são lidos.
- **Cartões**: Cartões guardados no Keychain, preenchidos com Touch ID nos campos de cartão. Desligado: Sem sugestão nos campos de cartão, e os cartões continuam no Keychain.
- **Câmera e Microfone**: Só os sites que você permitir abrem a câmera e veem a lista de dispositivos. Desligado: O macOS pergunta a cada site, e todos veem a lista de dispositivos.
- **Links Sem Rastreio**: Tira do endereço os marcadores de rastreio, como utm, fbclid e gclid, antes de a página abrir, como no Safari. Desligado: Os endereços abrem como vieram, com os marcadores de rastreio.
- **Bloqueio de Rastreadores**: Barra os rastreadores conhecidos da lista do EasyPrivacy em todos os sites, como a Prevenção de Rastreamento do Safari. Desligado: A lista sai da memória e dos sites, e os rastreadores voltam a carregar.
- **Relatório de Privacidade**: Quantos rastreadores o bloqueio barrou em cada site nos últimos 7 dias, no menu do cadeado, num modal e num card da aba nova, como no Safari. Desligado: Nada é contado, e o que já foi contado fica no disco.

## Vídeo e Som

- **Imagem Sobre Imagem**: Botão na barra, na aba e no canto do vídeo para soltar o vídeo numa janela flutuante. Desligado: Sem botão e sem script nas páginas, e o vídeo só vai para a janela pelo próprio site.
- **Imagem Sobre Imagem Automática**: O vídeo que está tocando vai para a janela quando você troca de aba ou minimiza, e volta quando você retorna. Desligado: O vídeo só vai para a janela pelo botão. Precisa de **Imagem Sobre Imagem**.
- **Player de Música**: Pílula na barra do topo com a música das abas, que abre com capa e controles. Desligado: Sem pílula e sem script nas páginas.
- **Music e Spotify no Player**: O player também mostra e controla os apps Music e Spotify do Mac. Desligado: O player mostra só a música das abas, e o Savanna não escuta os apps.
- **Volume por Aba**: Alto-falante na aba que toca som, com volume e mudo só para ela. Desligado: Sem alto-falante nas abas, e as páginas voltam ao volume delas.
- **Selo de Som**: Selo de som no ícone da aba que toca áudio ou vídeo, e no ponto do perfil quando ela é de outro perfil. Desligado: Sem selo nos ícones nem nos perfis.
- **Ícones que Seguem o Som**: Os ícones de som das abas e do player sobem e descem com o que toca, medido na própria página. Onde o site não deixa medir, a onda se mexe sozinha enquanto toca. Desligado: Os ícones de som ficam parados, e as páginas deixam de medir o som.
- **Mídias da Página**: Imagens, vídeos e áudios da aba numa grade, para copiar o endereço ou baixar com a sessão do perfil. Desligado: Some do menu e das abas, e nenhum script procura mídias.
- **Baixar Mídia**: Botão nas páginas de curso da Hotmart, do Circle, da Upward e da Altra, e no YouTube, no X e no Instagram, com Baixar Vídeo no hover, para baixar os vídeos com o yt-dlp. Desligado: Sem botão nos cursos nem no hover dos vídeos, e o que estava baixando fica pausado. Precisa de **Gerenciador de Downloads**. [Saiba mais](https://savannabrowser.com/pt/docs/cursos.md)
- **Transcrição**: O som de uma aba ou reunião vira texto no próprio Mac, sem internet. Desligado: Some do menu das abas, e nada ouve o som do Savanna.

## Reuniões e Agenda

- **Reunião Flutuante**: O Google Meet vai para uma janela por cima de tudo quando você sai da aba. Desligado: A reunião fica na aba quando você sai dela.
- **Notas do Meet**: Legendas, chat e suas notas das reuniões do Google Meet, salvos em Markdown ao sair da chamada. Desligado: Nenhum script entra no Meet e nada das reuniões é guardado. [Saiba mais](https://savannabrowser.com/pt/docs/notas-do-meet.md)
- **Notas Presenciais**: Fale ou escreva a qualquer momento com ⌥⌘N, e a IA devolve uma nota em Markdown para copiar, salvar ou compartilhar. Desligado: Sem botão nem atalho, e a nota sem salvar vai para a pasta das notas. [Saiba mais](https://savannabrowser.com/pt/docs/notas-presenciais.md)
- **Agenda**: Os eventos de todas as contas do Calendário do Mac num painel na barra do topo, só lendo. Desligado: Sem botão nem atalho, e o Savanna não lê o Calendário. [Saiba mais](https://savannabrowser.com/pt/docs/agenda.md)
- **Próximo Evento**: Nas abas do Google Agenda e do Meet, quanto falta para o próximo evento do Calendário, a partir de 30 minutos. Desligado: Sem selo nas abas, e o Savanna não lê o Calendário.
- **Checar Aparência**: Sua imagem na câmera num painel da barra do topo, com a troca de câmera e de microfone e o som do microfone, para conferir antes de uma reunião. Desligado: Some o botão da barra do topo, e a câmera e o microfone abertos por ele desligam.

## Produtividade

- **Tarefas**: Uma lista de tarefas em cada perfil, com abas salvas como tarefa e tarefas que a IA tira da página. Desligado: Sem botão nem atalho, e as tarefas ficam guardadas para quando voltar a ligar. [Saiba mais](https://savannabrowser.com/pt/docs/tarefas.md)
- **Tarefas no Lembretes**: As tarefas de cada perfil ficam numa lista do app Lembretes, nos dois sentidos, e aparecem no iPhone pelo iCloud. Desligado: As tarefas ficam só no Savanna, e as listas continuam no app Lembretes. Começa desligado. Precisa de **Tarefas**. [Saiba mais](https://savannabrowser.com/pt/docs/tarefas.md)
- **Lembretes**: Lembrar Desta Aba cria um lembrete no app Lembretes, que toca no Mac e no iPhone e reabre a página no perfil certo. Desligado: Sem Lembrar Desta Aba, e os lembretes criados continuam no app Lembretes. [Saiba mais](https://savannabrowser.com/pt/docs/lembretes.md)
- **Painel Pessoal**: Widgets de tarefas, lembretes, agenda, consumo das IAs, downloads, notas e histórico na aba nova, lidos só enquanto ela está à vista. Desligado: A aba nova volta a ter só o endereço. [Saiba mais](https://savannabrowser.com/pt/docs/painel-pessoal.md)
- **Siri e Atalhos**: Peça à Siri ou monte no app Atalhos: abrir sites, trocar de perfil, ler e resumir a página e as notas da reunião. Desligado: As ações continuam no app Atalhos, mas o Savanna recusa os pedidos.

## Para Desenvolvedores

- **Inspecionar Elemento**: Ferramentas de desenvolvedor no clique direito. Desligado: Some do clique direito das páginas.
- **Ferramentas por Site**: Seus CSS e scripts nos sites escolhidos. Desligado: Nenhum script ou CSS entra nas páginas.
- **Servidor MCP**: Claude Code, Codex e outros apps do Mac usam as abas de todos os perfis pelo kite-mcp. Desligado: Nenhum app de fora alcança o Savanna, e o socket fica fechado. Começa desligado. [Saiba mais](https://savannabrowser.com/pt/docs/servidor-mcp.md)
