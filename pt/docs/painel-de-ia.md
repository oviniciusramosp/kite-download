# Usar o Painel de IA

> Pergunte sobre a página, anexe arquivos e deixe a IA ler uma pasta

O painel de IA fica ao lado da página e conversa com o Claude, o Codex, o modelo da Apple ou uma API que você configurar.

## Abrir e Perguntar

- **⇧⌘E** abre e fecha o painel. **⇧⌘U** pede um resumo da página atual.
- **↩** envia a pergunta. Com a IA respondendo, **↩** para a resposta e manda a nova na hora, e **⌘↩** põe a pergunta na fila: ela aparece acima do campo e sai sozinha quando a resposta terminar. Parar, um erro ou um OK pendente seguram a fila. A seta manda uma pergunta da fila agora, e o X tira ela.
- Com **Usar Página** marcado, o texto da página (e o que estiver selecionado) vai junto da pergunta.
- Clique com o botão direito num trecho da página e escolha **Enviar para a IA** para perguntar só sobre ele.
- Arraste, cole ou escolha imagens, PDFs e arquivos no clipe para anexar.
- Segure o microfone e fale para ditar a pergunta. A transcrição é feita no próprio Mac. O texto aparece enquanto você fala, e o clique direito no microfone escolhe o idioma.

## Comentar Elementos da Página

**⇧⌘K** (ou o pin no campo do painel) liga o modo de comentar. O elemento sob o mouse fica destacado, e um clique abre o campo do comentário. Cada comentário vira um pin numerado na própria página.

- Os pins aparecem no painel, acima do campo. Clique num deles para ir até ele na página. Arraste para mudar a ordem, ou use o lápis e o X para mudar o texto e tirar.
- Clicar num pin da página, com o modo ligado, abre o comentário dele de novo.
- **esc** ou **Concluir** sai do modo. Os pins continuam na página.
- Ao enviar, cada pin vai com o seu comentário, o seletor do elemento, o texto, um trecho do HTML e uma foto dele. Depois os pins enviados saem da página, e o que foi junto fica na mensagem da conversa.
- Com uma pasta escolhida, os pins vão só com o comentário e o seletor, sem o conteúdo da página.

### Modo Desenvolvedor

Com o **Modo Desenvolvedor** ligado (Ajustes › Recursos), o comentário vira uma ferramenta de design:

- O botão **</>** no campo do comentário abre o **Estilo** do elemento, como no Figma: tamanho, espaço interno, margem, texto, fundo, borda, sombra e opacidade, com amostras de cor, steppers, slider e os valores comuns em dropdown. Cada mudança aparece na página na hora. As setas do teclado aumentam e diminuem os números (com ⇧, de 10 em 10). Aberto uma vez, ele já vem aberto nos próximos comentários, até você fechar.
- Os ajustes vão junto do comentário, como antes e depois de cada propriedade, para a IA levar para o código. Só os ajustes, sem texto, também valem como comentário. **Desfazer Ajustes**, **Limpar** ou tirar o pin devolve o elemento ao que era.
- O **clique direito** mostra a **Árvore de Elementos** do ponto: os pais em cima e o elemento do ponto embaixo, com a seta para abrir os filhos. O mouse numa linha destaca o elemento na página, e o clique escolhe esse elemento para comentar, mesmo um ícone pequeno.

## Sugestões Para Cada Site

Numa conversa nova, o painel sugere pedidos que combinam com o site aberto, como **Resumir o Vídeo** no YouTube, **Escrever uma Resposta** no Gmail ou **Revisar o Código** num pull request do GitHub. Nos outros sites aparecem as sugestões gerais.

**Criar a Sua…** guarda um pedido seu para o site aberto, e ele passa a aparecer entre as sugestões desse site no perfil. Clique com o botão direito numa sugestão sua para editar ou apagar.

## Escolher a IA e o Modelo

O nome no topo do painel troca a IA. Ao lado dele, o modelo e o esforço mostram o que vai responder, já com o padrão de cada conta. Para ter várias contas, veja [Conectar Mais Contas do Claude e do Codex](https://savannabrowser.com/pt/docs/contas-da-ia.md).

## A IA Usa o Navegador

Com **IAs Usam o Navegador** ligado em Ajustes › Recursos, o Claude, o Codex e o modelo da Apple podem abrir e trocar abas, ir a um endereço, ler a página, clicar, digitar e rolar. Cada passo aparece na resposta. Enviar formulário, abrir um site novo ou preencher senha pede o seu OK antes.

O modelo da Apple roda no próprio Mac e lê pouco de cada vez, então funciona melhor com um pedido por vez, como "abre o Gmail" ou "clica em Entrar".

## Trabalhar Numa Pasta

Com o Claude Code ou o Codex, **Escolher Pasta…** dá à IA uma pasta do seu Mac.

- A IA já começa podendo mudar arquivos da pasta. Para ela só ler, desligue **Pode Editar** no menu do modelo e do esforço. A escolha vale para toda pasta.
- Com uma pasta, a página fica de fora da pergunta e a IA não age nela, para o texto de um site não guiar o que a IA lê no seu Mac. Ligar **Usar Página** tira a pasta.
- Um comando fora do permitido pede o seu OK no painel, e o OK vale só para aquele comando.

## Conversas Guardadas

O relógio no topo abre o histórico das conversas do perfil, com busca. **Nova Conversa** começa outra. Uma conversa vazia some ao fechar o painel.

Em **Fora do Savanna**, no mesmo histórico, ficam as conversas do Claude Code e do Codex que você abriu no Terminal ou no editor, de cada conta conectada. Escolha uma para ver as mensagens e continuar de onde parou, na mesma pasta. Ela só entra no histórico do perfil quando você escreve nela. Desligue em Ajustes › Recursos › Conversas Fora do Savanna.

## A IA Conhece o Savanna

Quando a pergunta é sobre o Savanna, como "como adiciono outra conta do Claude?", a IA recebe os artigos desta Central de Ajuda que respondem a ela. Dá para desligar em **Ajustes › Recursos › Ajuda na IA**.
