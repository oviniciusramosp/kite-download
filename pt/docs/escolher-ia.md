# Configurar a Sua IA

> Claude Code, Codex, Apple Intelligence, chaves de API, Ollama e comando próprio

A IA é opcional. Quando você quiser, o Savanna conversa com a IA que você já tem. As IAs ficam em **Ajustes › IA**: a lista à esquerda mostra as conectadas com um ✓ verde, e o **+** adiciona outras.

## Qual Escolher

| IA | Tipo | Precisa de | Bom para |
|---|---|---|---|
| **Claude** (Claude Code) | CLI no Mac | O Claude Code instalado e logado | Usar a assinatura do Claude, agir na página e trabalhar numa pasta |
| **ChatGPT** (Codex) | CLI no Mac | O Codex instalado e logado | Usar a assinatura do ChatGPT, agir na página e trabalhar numa pasta |
| **Apple Intelligence** | Modelo da Apple no Mac | macOS 26 e Apple Intelligence ligada | Perguntas rápidas, sem internet e sem conta |
| **Claude** | API da Anthropic | Chave de console.anthropic.com | Pagar por uso, sem a CLI |
| **ChatGPT** | API compatível com OpenAI | Chave de platform.openai.com | Pagar por uso, sem a CLI |
| **Gemini** | API compatível com OpenAI | Chave de aistudio.google.com | Os modelos do Google |
| **OpenRouter** | API compatível com OpenAI | Chave do OpenRouter | Muitos modelos com uma chave só |
| **Ollama** | API compatível com OpenAI | O Ollama rodando no Mac | Modelos locais, sem chave |
| **Outra API** | API compatível com OpenAI | URL base e, se pedir, chave | Qualquer serviço no formato da OpenAI |
| **Comando Próprio** | CLI no Mac | Um comando que leia a entrada padrão | Ferramentas suas |
| **Bot do Telegram** | Bot do Telegram | A sua conta do Telegram | Conversar com bots. Veja [Conectar o Telegram](https://oviniciusramosp.github.io/kite-download/pt/docs/telegram.md) |

Só o Claude Code e o Codex agem nas páginas e trabalham numa pasta. A Apple Intelligence e as APIs respondem sobre a página, mas não clicam nem leem arquivos.

## Claude Code e Codex

Eles usam a assinatura que você já paga, sem chave de API.

1. Instale o [Claude Code](https://docs.claude.com/en/docs/claude-code) ou o [Codex](https://github.com/openai/codex) e entre na sua conta pelo Terminal (`claude` ou `codex`) uma vez.
2. Abra o Savanna. As duas já vêm na lista de **Ajustes › IA**, e ficam com ✓ quando o Savanna encontra o comando com login.
3. No painel de IA (⇧⌘E), escolha a IA pelo nome no topo.

O modelo e o esforço padrão vêm da configuração da própria CLI (`settings.json` do Claude Code, `config.toml` do Codex). No painel, o modelo e o esforço ao lado do nome trocam só para aquela conversa. Para usar a conta pessoal e a do trabalho lado a lado, veja [Conectar Mais Contas do Claude e do Codex](https://oviniciusramosp.github.io/kite-download/pt/docs/contas-da-ia.md).

Se aparecer "Não encontrei o comando", instale a CLI, entre na conta pelo Terminal e tente de novo. Para uma pasta de configuração fora do padrão, preencha **Pasta da Config** na IA, em **Ajustes › IA**.

## Apple Intelligence

O modelo da Apple roda no próprio Mac, sem internet. Ele pede o macOS 26 ou mais recente, um Mac compatível e o Apple Intelligence ligado nos Ajustes do Sistema. A memória do modelo é pequena, então páginas longas entram só em parte.

## Chaves de API

1. Em **Ajustes › IA**, clique em **+** e escolha a API (Claude, ChatGPT, Gemini, OpenRouter ou Ollama), ou **Outra API Compatível com OpenAI**.
2. Cole a chave em **Chave de API** e clique em **Salvar no Keychain**. A chave fica no Keychain do macOS e só vai para a **URL base** daquela IA.
3. Escolha o **Modelo**, ou use **Buscar Modelos da Conta** para ver a lista da sua conta.
4. **Testar** confere a conexão, e **Usar como Padrão** faz dela a IA de todos os perfis.

Para o Ollama, deixe o app rodando e escolha o modelo baixado (como `llama3.2`). Ele não pede chave.

## Comando Próprio

Escolha **Comando Próprio** no **+**. O Savanna manda a pergunta e a página pela entrada padrão (stdin) e mostra o que o comando imprimir. Use um comando que não execute ações sozinho, porque o texto da página vai junto.

## Uma IA por Perfil

A IA padrão vale para todos os perfis. Para um perfil ter a própria, clique nele com o botão direito, escolha **Editar…** e troque **IA** para **Só deste Perfil**. Depois escolha a IA no painel com esse perfil aberto. A IA, o modelo e a pasta escolhidos ali não mudam os outros perfis.

## Segurança

- O texto de uma página é tratado como dado, nunca como ordem. Sem pasta escolhida, as CLIs rodam sem ferramentas de arquivo, e o painel não baixa imagens das respostas.
- Com uma pasta, a IA começa em **Só Leitura**, e a página fica de fora da pergunta. **Pode Editar** deixa a IA mudar arquivos. Um comando fora do permitido pede o seu OK, que vale só para aquele texto exato.
- Para agir na página, a IA pede o seu OK antes de enviar, comprar, apagar, preencher senha ou cartão e rodar script. Veja [O Que as IAs Podem Fazer](https://oviniciusramosp.github.io/kite-download/pt/docs/ferramentas-dos-agentes.md).
- **Ajustes › Notificações › Avisos das IAs** escolhe quando cada IA avisa: resposta pronta, pedido de OK, erro e consumo perto do limite, com horário silencioso.
