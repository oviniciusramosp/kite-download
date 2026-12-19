# Conectar o Telegram

> Entre com a sua conta do Telegram para conversar com bots no painel de IA

O Savanna fala com o Telegram pela TDLib, a biblioteca oficial dos apps do Telegram. Você entra uma vez com a sua conta, e o Savanna conversa com os bots como você conversa no app. O token do bot não serve para isso: com ele, o Savanna tiraria as mensagens do programa que hoje responde pelo bot.

## Ligar o Telegram

1. Abra Ajustes › Recursos e ligue **Telegram**. A aba **Telegram** aparece em Ajustes.
2. Se a TDLib não estiver no Mac, clique em **Instalar com Homebrew**. O Terminal abre com `brew install tdlib`. Quando terminar, feche a janela e volte ao Savanna.

## Criar a Chave do App

O Telegram pede que cada app tenha a própria chave, ligada à sua conta.

1. Clique em **Criar Chave em my.telegram.org** e entre com o seu telefone.
2. Abra **API development tools** e preencha o formulário (nome e endereço curto do app, qualquer um serve).
3. Copie o **api_id** e o **api_hash** para os campos da aba Telegram e clique em **Salvar Chave**.

A chave fica no Keychain do Mac, nunca em arquivo.

## Entrar na Conta

1. Escreva o seu telefone com o código do país, como `+55 11 91234-5678`, e clique em **Entrar**.
2. O código chega no app do Telegram (ou por SMS). Escreva e clique em **Confirmar**.
3. Se a conta tiver senha de duas etapas, o Savanna pede também.

A sessão fica cifrada em `~/Library/Application Support/Kite/Telegram`, com a chave no Keychain. **Sair** tira o Savanna da conta e apaga a sessão do Mac.

## Conversar com Bots

1. Com a conta conectada, escreva em **Bots** o @nome de cada bot, separados por espaço, como `@meu_bot @outro_bot`, e clique em **Adicionar**. Serve qualquer bot, não só os que você criou no BotFather.
2. No painel de IA (⇧⌘E), escolha o bot no menu do nome da IA, como qualquer outra IA.
3. A pergunta vai para o bot pela sua conta, e a resposta aparece nos mesmos balões, com formatação, fotos, arquivos e os botões que o bot oferecer.

- **Usar Página** começa desligado para os bots. Ligado, vão o título, o endereço e o texto da página (ou o trecho selecionado), cortados para caber numa mensagem do Telegram.
- Botões de link abrem numa aba nova. Botões de ação avisam o bot e mostram o que ele responder.
- Arquivos só são baixados quando você clica, e aparecem no Finder sem abrir.
- O bot guarda a conversa dele: só a pergunta nova vai a cada vez.

## O Que o Savanna Vê

A conta logada recebe todas as suas conversas do Telegram, como qualquer app do Telegram. O Savanna só lê as conversas com os bots que você adicionou, e a página atual só vai para um bot quando você manda.

## Memória

A TDLib é pesada (dezenas de MB). Ela só abre quando você entra na conta ou conversa com um bot, e fecha sozinha depois de 5 minutos parada. Desligar o recurso fecha na hora e guarda a sessão para quando voltar a ligar.
