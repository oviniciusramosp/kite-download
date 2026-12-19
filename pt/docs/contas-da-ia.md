# Conectar Mais Contas do Claude e do Codex

> Use a conta pessoal e a do trabalho lado a lado no painel de IA

O painel de IA usa o Claude Code e o Codex que já estão instalados no seu Mac, com a assinatura de cada conta. Não precisa de chave de API. Cada conta extra fica numa pasta só dela, com o próprio login, e aparece no menu do painel ao lado das outras.

## Adicionar Uma Conta

1. Abra o painel de IA (⇧⌘E).
2. Clique no nome da IA, no topo do painel.
3. Escolha **Adicionar Conta do Claude…** ou **Adicionar Conta do Codex…**
4. O Terminal abre com o login. Entre com a outra conta no navegador que ele abrir.
5. Quando o Terminal disser que está pronto, feche a janela e volte ao Savanna.

A conta nova aparece no menu como **Claude (seu e-mail)** ou **Codex (seu e-mail)**. O Savanna guarda o login dela em `~/.claude-conta-2` ou `~/.codex-conta-2` (o número sobe a cada conta nova).

## Trocar de Conta na Conversa

- No menu do nome da IA, escolha a conta que vai responder. A próxima pergunta já vai por ela.
- O círculo com as iniciais, ao lado do nome, mostra a conta em uso. Passe o mouse para ver o e-mail e o plano.
- Clicar nas iniciais abre o login de novo para **aquela** conta. Use isso para entrar com outro e-mail no lugar do atual.

## Uma Conta por Perfil

Cada perfil pode ter a própria IA. Clique com o botão direito no perfil, na barra lateral, escolha **Editar…** e troque **IA** para **Só deste Perfil** e escolha a conta no painel com esse perfil aberto. Assim o perfil do trabalho pergunta pela conta do trabalho, e o pessoal pela sua.

## Contas Que Você Já Tem

Se você já usa outras pastas do Claude Code (como `~/.claude-trabalho`) ou do Codex (como `~/.codex-trabalho`), o Savanna encontra as que têm login e as põe no menu sozinho.

Para apontar uma pasta à mão, vá em **Ajustes › IA**, escolha a IA e preencha **Pasta da Config**. Vazio usa a pasta padrão (`~/.claude` ou `~/.codex`).

## Tirar Uma Conta

Em **Ajustes › IA**, escolha a conta e clique em **−**. Para que ela não volte, apague também a pasta dela (por exemplo `~/.claude-conta-2`) no Finder. Isso desfaz o login só daquela conta.

## Bom Saber

- O login do app Claude para Mac é outro. O Savanna não lê nem muda a conta dele.
- O modelo e o esforço padrão de cada conta vêm dos ajustes dela (`settings.json` do Claude Code, `config.toml` do Codex).
- Uma conversa que continua na mesma pasta de projeto só segue com a mesma conta. Trocar de conta começa a conversa da CLI do zero, com o histórico que está na tela.
