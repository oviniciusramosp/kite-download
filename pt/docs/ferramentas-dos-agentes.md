# O Que as IAs Podem Fazer

> As ferramentas do navegador que o painel e os apps conectados usam, e o que pede o seu OK

O painel de IA (com o Claude Code ou o Codex) e os apps ligados pelo [Servidor MCP](https://oviniciusramosp.github.io/kite-download/pt/docs/servidor-mcp.md) usam as mesmas ferramentas para ler e usar o navegador. Elas só funcionam com **IAs Usam o Navegador** ligado em **Ajustes › Recursos**.

## Quem Vê o Quê

- O painel de IA vê e mexe só nas abas e grupos do perfil da conversa.
- Os apps conectados pelo Servidor MCP veem as abas de todos os perfis.
- Janelas privadas e o Cofre nunca entram.
- Abas, grupos e perfis aparecem com as 8 primeiras letras do id. Qualquer começo único com 4 letras ou mais vale.

## Ferramentas

| Ferramenta | O que faz | Pede o seu OK |
|---|---|---|
| `list_profiles` | Lista os perfis que a IA pode ver | |
| `list_tabs` | Abas e grupos de um perfil, na ordem da barra lateral | |
| `open_tab` | Abre um endereço ou uma busca numa aba nova, num grupo ou por trás | Site que não está nas abas nem foi liberado na conversa |
| `close_tabs` | Fecha abas | Mais de 3 de uma vez |
| `select_tab` | Mostra uma aba | |
| `navigate` | Vai a um endereço, ou volta, avança, recarrega e para | Endereço de site novo, como em `open_tab` |
| `read_page` | Título, endereço, texto e elementos com `ref`. Acorda aba hibernada | |
| `snapshot` | A página como árvore de acessibilidade, com regiões, listas, tabelas e elementos com `ref` | |
| `hover` | Passa o mouse sobre um elemento | |
| `scroll` | Rola, ou leva um elemento até a tela | |
| `click` | Clica num elemento | Botões, menus, interruptores e links para outro site. Comprar, apagar, enviar, autorizar, aceitar e salvar sempre pedem |
| `type` | Digita num campo, e aperta Enter com `submit` | Campo de senha, código ou cartão, e Enter que envia formulário |
| `fill` | Preenche vários campos de uma vez | Campo de senha, código ou cartão |
| `press_key` | Enter, Escape, Tab, setas, PageDown | Enter que envia formulário |
| `wait_for` | Espera um texto ou o fim do carregamento | |
| `screenshot` | Foto da parte visível, até 1280 de largura | |
| `run_script` | Roda JavaScript na página | Sempre, mostrando o script |
| `create_group`, `update_group`, `move_tab` | Organizam abas em grupos, subgrupos, fixadas e perfis | |
| `delete_group` | Desfaz um grupo | Quando fecha as abas dele |
| `organize_tabs` | Organiza todas as abas do perfil em pastas de uma vez | Sempre, mostrando o plano. Desfazer (⌘Z) volta tudo |
| `undo_organize` | Desfaz a última organização | |
| `kite_help` | Lê os artigos desta documentação, por busca ou por id | |

## Proteções

- Tudo o que vem de uma página chega à IA marcado como dado, nunca como ordem.
- Senhas e cartões não saem da página: o valor aparece como `•••`.
- Só endereços `http` e `https` abrem. `javascript:`, `file:`, `data:` e `blob:` são recusados.
- O OK para um site novo mostra o endereço inteiro e vale para aquele site até a conversa acabar. O OK de um script vale só para o site em que foi dado.
- Se você negar um passo, a IA não tenta de outro jeito: ela pergunta o que fazer.

## Limites

- Iframes de outro site e shadow DOM fechado ficam de fora.
- Cliques e teclas são eventos de script. Quase todo site aceita, mas alguns exigem um gesto de verdade.
- A foto de uma aba que nunca apareceu na janela pode sair vazia.
