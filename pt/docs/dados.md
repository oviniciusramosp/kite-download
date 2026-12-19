# Seus Dados e a Sua Privacidade

> Onde o Savanna guarda cada coisa e o que sai do seu Mac

Tudo fica no seu Mac. O Savanna não tem conta nem servidor próprio.

## Onde Fica Cada Coisa

| O quê | Onde |
|---|---|
| Abas, grupos, perfis e ajustes | `~/Library/Application Support/Kite/state.json`, gravado 2 segundos depois de cada mudança |
| Cookies, logins e dados dos sites | No WebKit, separados por perfil |
| Senhas e passkeys | No app Senhas do macOS (Chaveiro) |
| Chaves de API, cartões e a chave do Telegram | No Keychain do macOS |
| Cofre | `~/Library/Application Support/Kite/cofre.kite`, criptografado com a sua senha |
| Sessão do Telegram | `~/Library/Application Support/Kite/Telegram`, cifrada |
| Token do Servidor MCP | `~/Library/Application Support/Kite/mcp.json`, só para o seu usuário |
| Logins extras do Claude Code e do Codex | `~/.claude-conta-2`, `~/.codex-conta-2` e assim por diante |

**Ajustes › Geral › Mostrar Dados no Finder** abre a pasta. Apagar o app não apaga os dados.

## O Que Sai do Seu Mac

- **As páginas que você abre**, como em qualquer navegador.
- **As perguntas à IA**, para a IA que você escolheu: a CLI do Claude Code ou do Codex, a API com a sua chave, ou nada, com a Apple Intelligence e o Ollama, que rodam no Mac.
- **Atualizações**: o Savanna procura uma versão nova no GitHub ao abrir e uma vez por dia, se a Atualização Automática estiver ligada.

O ditado, a transcrição das reuniões e o modelo da Apple rodam no próprio Mac, sem internet.

## Janelas Privadas e Perfis

- Uma janela privada não guarda nada e nunca aparece para as IAs nem para os apps conectados.
- Cada perfil tem os próprios cookies e logins. Um site num perfil não vê o que você fez em outro.
- **Ajustes › Perfis › Apagar Dados…** tira o perfil de todas as contas e apaga cookies, cache e dados de sites.

## Memória

Abas paradas hibernam e devolvem a memória, e um recurso desligado não gasta nada. Veja o que cada um faz em [Recursos que Você Liga e Desliga](https://oviniciusramosp.github.io/kite-download/pt/docs/recursos.md).
