# Documentação Para IAs

> llms.txt, Markdown de cada seção e como dar este conhecimento a uma IA

Esta documentação também existe em texto puro, pensado para IAs. Assim, o Claude, o ChatGPT ou qualquer agente consegue aprender a configurar e usar o Savanna e responder com os nomes certos dos menus.

## Arquivos

| Arquivo | O que tem |
|---|---|
| [`/llms.txt`](https://oviniciusramosp.github.io/kite-download/llms.txt) | O índice no formato [llms.txt](https://llmstxt.org), com um link para o Markdown de cada seção, em inglês e português |
| [`/llms-full.txt`](https://oviniciusramosp.github.io/kite-download/llms-full.txt) | A documentação inteira em inglês, num arquivo só |
| [`/pt/llms-full.txt`](https://oviniciusramosp.github.io/kite-download/pt/llms-full.txt) | A documentação inteira em português, num arquivo só |
| `/pt/docs/<seção>.md` | Cada seção em Markdown, como [comecar.md](https://oviniciusramosp.github.io/kite-download/pt/docs/comecar.md) |

Em cada seção desta página, o botão **Copiar Markdown** copia o texto dela, e no topo **Copiar Tudo** copia a documentação inteira, para colar numa conversa.

## Dar à Sua IA

- **Numa conversa**: cole o endereço do `llms-full.txt` e peça para a IA ler, ou use **Copiar Tudo** e cole.
- **Num projeto do Claude ou num GPT**: baixe o `llms-full.txt` e anexe como conhecimento.
- **No Claude Code, Codex, Cursor e outros apps com MCP**: ligue o [Servidor MCP](https://oviniciusramosp.github.io/kite-download/pt/docs/servidor-mcp.md). A ferramenta `kite_help` lê estes mesmos artigos direto do app instalado, na versão dele e sem internet.

## Dentro do App

O painel de IA do Savanna já conhece estes artigos. Quando a pergunta é sobre o Savanna, os artigos que respondem a ela vão junto da pergunta. Veja [Sobre a Central de Ajuda](https://oviniciusramosp.github.io/kite-download/pt/docs/central-de-ajuda.md).

## A Ferramenta kite_help

Pelo Servidor MCP, `kite_help` aceita:

- nenhum argumento, para a lista de artigos com id, título e resumo
- `query`, para o artigo que mais responde, inteiro, e até 4 outros
- `article`, para um artigo pelo id
- `language` (`pt`, `en` ou `es`), para trocar o idioma, que por padrão é o do app
