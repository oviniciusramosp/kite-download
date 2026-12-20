# Ferramentas do site

## Páginas

`index.html` (inglês) e `pt/index.html` saem do mesmo modelo:

```
cd tools/filme && npm install
python3 tools/site.py
```

O tour mostra prints reais do Kite dentro do MacBook Pro dos "Product Bezels" da Apple (developer.apple.com/design/resources). A licença da Apple só permite a moldura junto de um print do app, nunca o PNG sozinho, então o `macbook-pro.png` não entra no repositório. O `tools/telas.py` grava `telas/mesa.webp` (a moldura com um papel de parede nosso e a primeira janela do Kite já na tela) e as janelas de cada cena em `telas/*.webp`, em 2880 x 1800.

```
python3 tools/telas.py /pasta/com/os/prints   # tem macbook-pro.png e os PNGs de 2880 x 1800 do Kite
python3 tools/site.py
```

Os prints saem do Kite compilado como o `scripts/test-app.sh` faz, numa pasta de usuário temporária, em inglês, com o apple.com aberto. O MacBook fica parado, com barra de menus em HTML e a janela ocupando quase toda a tela. Ele começa embaixo do título e cresce com a rolagem até encher a tela (fim do `demo.js`). A ordem das cenas, os prints de cada uma e onde o cursor clica ficam em `TOUR`, no `site.py`, e o `demo.js` move o cursor e troca os prints.

Os cartões numerados (`MORE`) animam só quando estão inteiros na tela, no máximo dois por vez. Eles são a interface do Kite redesenhada em HTML e SVG pelo `tools/cartoes.py`, com as medidas, cores e transições do código do app (`Sources/Kite/UI`), e animada pelo `cartoes.js` com a Motion (`vendor/motion.js`, MIT, licença em `vendor/motion-LICENSE.md`): hover, cliques, dicas e troca de símbolos. Os cartões de leveza (`LIGHT`) desenham, no `vidro.js`, ícones de vidro em 3D num canvas 2D: cada peça é um sólido extrudado com as paredes ordenadas por profundidade, entra uma a uma, gira e acende em azul. Só anima com o cartão na tela. Com "Reduzir movimento", nada se desloca.

As cores seguem a paleta da Apple (#f5f5f7, #1d1d1f, #0071e3 e as do escuro). O botão do topo troca entre claro e escuro e guarda a escolha; sem escolha, segue o Mac.

A versão do selo "Beta" vem do `index.html` atual. Ao publicar uma versão nova, mude o número ali e rode de novo.

Os botões de baixar apontam para `releases/latest/download/Savanna.dmg`, o DMG da release mais nova deste repositório, que o `scripts/publicar-versao.sh` do kite-browser cria. O `Kite.zip` da raiz fica só para os links antigos e não é mais atualizado.

## Filme

A animação está em `filme/reveal.html` e é desenhada quadro a quadro pelo Playwright, que manda as imagens para o ffmpeg. A trilha é sintetizada por `filme/music.py`, sem amostras de terceiros.

```
cd tools/filme && npm install
cp ../../app-en.jpg ../../app-pt.jpg .
python3 music.py trilha.wav 66
KITE_NOVIDADES=/caminho/do/kite-browser/Resources/Novidades.md node render.js pt mudo-pt.mp4 30
ffmpeg -i mudo-pt.mp4 -i trilha.wav -c:v copy -c:a aac -shortest -movflags +faststart filme-pt.mp4
ffmpeg -i filme-pt.mp4 -c:v libx264 -crf 23 -c:a aac -b:a 128k -movflags +faststart ../../film-pt.mp4
```

`node render.js en saida.mp4 1 0 66 /tmp/quadros` grava um PNG por segundo para conferir sem gerar o vídeo.
A lista do "e muito mais" vem dos títulos do `Novidades.md` do Kite.

## SF Symbols das telas

Os ícones dentro das telas do Kite (cartões numerados) são os SF Symbols de verdade, exportados no Mac em vetor
(regular, medium, semibold e bold, 64 pt) e conferidos contra o desenho do próprio macOS. Eles ficam só dentro das
telas, como num print, e nunca como ícone solto do site. Os SVGs não entram neste repositório: ficam no branch privado
`claude/site-shots-raw` do kite-browser, em `site-sf2/`. Para gerar o site, copie as quatro pastas para `tools/sf/`
(ou aponte `KITE_SF` para elas). O `site.py` para com um erro se faltar algum símbolo.

## Documentação

`docs/index.html` (inglês), `pt/docs/index.html` e os arquivos para IAs (`llms.txt`, `llms-full.txt`, `pt/llms-full.txt` e o `.md` de cada seção) saem do `tools/docs.py`:

```
cd tools/filme && npm install
python3 tools/docs.py /caminho/do/kite-browser
```

As seções vêm de três lugares:

- `tools/docs/<idioma>/*.md`: as escritas para o site (começar, IA, atalhos, agentes, ajustes e dados).
- `Resources/Ajuda/<idioma>/*.md` do kite-browser: os artigos da Central de Ajuda, os mesmos que o app mostra e que a ferramenta `kite_help` do Servidor MCP lê.
- `Sources/Kite/Features/Features.swift` e `Resources/l10n/traducoes.tsv` do kite-browser: a lista de Recursos, com o que cada um faz e o que muda desligado.

A ordem da barra lateral fica em `NAV`, no `docs.py`. Um artigo novo da Ajuda que não está lá entra no fim de Navegação, com um aviso. Rode de novo depois de cada versão do app para a documentação acompanhar. O estilo fica em `docs.css` e o comportamento (item atual, filtro, Copiar Markdown) em `docs.js`.

## SEO, ícones e imagens de compartilhamento

O cabeçalho de todas as páginas (título, descrição, endereço canônico, hreflang, Open Graph, cartão do X, ícones e dados estruturados JSON-LD) sai do `tools/seo.py`, que o `site.py` e o `docs.py` usam. `INDEXAR = False` ali põe o noindex de volta em tudo.

```
python3 tools/seo.py                          # sitemap.xml e site.webmanifest
python3 tools/marca.py /caminho/do/kite-browser   # ícones e imagens de OG
```

O `marca.py` monta o `icon.svg` com as camadas do ícone do Icon Composer (`Resources/AppIcon.icon` do kite-browser), sem o vidro do macOS 26, e fotografa no Chromium do Playwright o `icon.png` (512), o `icon-192.png`, o `apple-touch-icon.png`, o `favicon.ico` e as imagens de compartilhamento de 1200 x 630 (`og-en.png`, `og-pt.png`, `og-docs-en.png` e `og-docs-pt.png`). Rode de novo quando o ícone do app mudar. Depois de publicar, mande o `sitemap.xml` no Google Search Console.

## Domínio

O site fica em `https://savannabrowser.com/`, pelo GitHub Pages com o arquivo `CNAME`. O endereço antigo (`oviniciusramosp.github.io/kite-download/`) redireciona para ele. Os endereços absolutos saem do `BASE` do `tools/seo.py`.
