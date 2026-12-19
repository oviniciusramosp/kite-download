# Cofre

> Uma janela privada que guarda as abas e os logins, aberta só com senha

O Cofre é uma janela privada que não some ao fechar. As abas e os logins dela ficam guardados criptografados no Mac e só voltam com a sua senha.

## Abrir o Cofre

1. Escolha **Arquivo › Abrir Cofre…** ou aperte ⌥⇧⌘N.
2. Na primeira vez, crie uma senha. Nas próximas, digite a senha e clique em **Abrir**.

As abas aparecem como você deixou, e os sites em que você entrou continuam com o login.

## Trancar

Clique no cadeado da barra lateral, escolha **Arquivo › Trancar Cofre** (⌃⌘L) ou feche a janela. O Cofre também tranca sozinho quando o Mac dorme, a tela bloqueia ou outra pessoa entra no Mac.

Ao trancar, o Savanna grava as abas e os cookies, fecha as páginas e apaga a sessão da memória.

## Trocar a Senha

Com o Cofre aberto, clique nos três pontos da barra lateral e escolha **Trocar Senha…**. A senha atual é pedida de novo.

## Senha de Fachada

Uma segunda senha que abre outro cofre, separado, para mostrar no lugar do verdadeiro. Com o Cofre aberto, clique nos três pontos da barra lateral e escolha **Senha de Fachada…**.

Depois, tranque e abra com a senha de fachada para deixar lá as abas que quiser. Os dois cofres ficam no mesmo arquivo, que tem sempre o mesmo tamanho, e a tela é igual nos dois, inclusive o menu. Pela tela, não dá para saber qual senha é a verdadeira.

No cofre verdadeiro, o mesmo menu troca ou tira a senha de fachada. Tirar apaga o cofre de fachada e as abas dele. O Cofre não usa Touch ID, que entregaria qual senha é a verdadeira.

## Se Esquecer a Senha

Não há como recuperar. Na tela da senha, **Apagar Cofre…** apaga tudo o que estava guardado para você começar outro.

## O Que Fica Guardado

- O endereço e o título de cada aba, e qual estava aberta.
- Os cookies dos sites, que mantêm os logins.

O resto dos dados dos sites, como o armazenamento local, vale só enquanto o Cofre está aberto, então alguns sites pedem login de novo. O Cofre não guarda histórico, ícones nem downloads, e nada dele vai para a IA.

O arquivo fica em `~/Library/Application Support/Kite/cofre.kite`, criptografado com AES-GCM e uma chave tirada da senha.
