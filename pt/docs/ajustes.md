# Todos os Ajustes

> Cada aba de Ajustes e o que ela muda

Abra os ajustes com **⌘,** ou no menu **Savanna Browser › Ajustes…**. As abas ficam à esquerda. Algumas só aparecem com o recurso delas ligado, como **Extensões** e **Telegram**.

## Geral

- **Busca**: o **Buscador** (Google, DuckDuckGo, Kagi, Bing ou Perplexity), o **Modelo de URL** de um buscador seu, em que `%s` vira o termo, e a **Página de nova aba**.
- **Idioma**: português, inglês, espanhol ou o do Mac. Vale quando o app abrir de novo.
- **Ícone do App**: o ícone que aparece no Dock.
- **Aparência**: o **Modo Minimalista** deixa a barra lateral, os pontos dos perfis e os destaques em cinza, sem a cor do perfil.
- **Favoritos**: se um favorito novo fora de pasta vale **Só deste Perfil** ou para **Todos os Perfis**.
- **Atualizações**: **Atualizar Automaticamente**, a versão instalada e **Procurar Atualizações**.
- **Sistema**: tornar o Savanna o navegador padrão e **Mostrar Dados no Finder**.

## Recursos

A lista de tudo o que pode ser ligado e desligado, em grupos, com busca. Um recurso desligado não carrega nada e devolve a memória que usava. O **?** ao lado de alguns abre o artigo dele. A lista completa, com o que cada um faz e o que muda desligado, está em [Recursos que Você Liga e Desliga](https://oviniciusramosp.github.io/kite-download/pt/docs/recursos.md).

Alguns recursos têm ajustes próprios logo abaixo:

- **Memória**: a **Memória Máxima** do Savanna (padrão 6 GB), **Hibernar Abas Paradas** (padrão 20 minutos), **Abas Carregadas ao Mesmo Tempo**, **Manter Abas Fixadas Sempre Ativas**, os **Sites Protegidos**, que nunca hibernam (padrão Meet, Zoom e Teams), a memória em uso agora e **Liberar Memória**.
- **Modo Escuro nos Sites**: a lista de sites, ou **Todos os Sites** com exceções.
- **Ler Depois**: por quanto tempo as páginas lidas ficam em Concluídas (**Manter Concluídas**, padrão 7 dias).
- **Notas do Meet**: **Começar Sozinha em Toda Reunião**, **Capturar com o Painel Fechado** e a pasta das notas de cada perfil.
- **Notas Presenciais**: a pasta onde **Salvar** grava as notas.
- **Imagem Sobre Imagem Automática**, **Contador de Não Lidos** e **Botão Flutuante de IA**: os sites em que eles ficam desligados.
- **Servidor MCP**: os apps conectados, **Conectar** para cada app encontrado, **Copiar Configuração** e **Trocar Token**. Veja [Usar o Savanna em Outros Apps de IA](https://oviniciusramosp.github.io/kite-download/pt/docs/servidor-mcp.md).

## Perfis

A lista dos perfis, com **Adicionar Perfil…**, **Editar…**, **Apagar Dados…** e a lixeira. Em **Editar…**:

- **Geral**: nome, avatar (um símbolo, um emoji ou uma foto) e cor.
- **Sessão e Logins**: a sessão própria do perfil, ou a mesma de outro perfil.
- **Compartilhamento**: se as abas fixadas valem em todos os perfis, se o bloqueio usa as regras de todos e se a IA é a de todos ou **Só deste Perfil**.
- **E-mail Principal da Conta** e **Outros E-mails**: os e-mails sugeridos nos campos de login desse perfil.
- Os sites com câmera, microfone e notificações permitidos ou bloqueados nesse perfil.

## Notificações

- **Notificações dos Sites**: os sites que podem avisar, por perfil. Eles avisam enquanto a aba está aberta, e por isso a aba não hiberna.
- **Avisos das IAs**: para cada IA, quando ela avisa (**Resposta Pronta**, **Pedido de OK**, **Erro** e **Consumo Perto do Limite**) e o **Horário Silencioso**.

## Senhas

- **Senhas**: **Sugerir nos Campos de Login** mostra as senhas salvas no macOS logo abaixo dos campos. **Abrir Senhas** abre o app Senhas do Mac.
- **Passkeys**: o acesso às suas passkeys e **Usar a Ponte do Savanna**, que pede a passkey direto ao macOS quando a Apple libera a permissão para o app.
- **Cartões**: cartões guardados no Keychain, preenchidos com Touch ID nos campos de cartão. O número, o nome e a validade ficam só no Keychain do Savanna.

## Ferramentas

Regras suas de CSS e JavaScript que rodam nos sites que você escolher, sem extensão. Cada regra tem os sites, o momento em que o JavaScript roda e o **Modo isolado**, que libera `kite.ask("pergunta")` para abrir a IA com a página como contexto. **Aplicar e Recarregar** testa na hora.

## Bloqueio

- **Bloquear anúncios e rastreadores**, com o bloqueador do WebKit, o mesmo do Safari.
- **Domínios bloqueados**, um por linha, além da lista que já vem.
- **Sites onde o bloqueio fica desligado**.
- **Regras avançadas**, uma lista no formato `WKContentRuleList` do WebKit, aplicada com **Aplicar Regras**.

O bloqueio de um site também troca pelo cadeado do endereço.

## IA

As IAs conectadas, com **+** para adicionar e **−** para tirar. Cada uma mostra o tipo, o modelo, a chave (para as APIs), a **Pasta da Config** (para o Claude Code e o Codex), **Testar** e **Usar como Padrão**. Veja [Configurar a Sua IA](https://oviniciusramosp.github.io/kite-download/pt/docs/escolher-ia.md).

## Extensões

As extensões do Chrome instaladas, os perfis em que cada uma roda e as permissões dela por site. Veja [Extensões do Chrome](https://oviniciusramosp.github.io/kite-download/pt/docs/extensoes.md).

## Telegram

A chave do app no Telegram, o login da sua conta e os bots que aparecem no painel de IA. Veja [Conectar o Telegram](https://oviniciusramosp.github.io/kite-download/pt/docs/telegram.md).
