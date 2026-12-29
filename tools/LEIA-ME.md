# Ferramentas do site

## Páginas

`index.html` (inglês) e `pt/index.html` saem do mesmo modelo:

```
cd tools/filme && npm install
python3 tools/site.py
```

A página segue o padrão do shotbase.com: título, botão de baixar e logo embaixo o filme (`film-en.mp4` e `film-pt.mp4`), que toca sem som enquanto está na tela e cresce um pouco ao subir. Ver com Som volta ao começo com som e controles. Com "Reduzir movimento", o filme não toca sozinho e nada se desloca.

Depois do filme vêm a faixa "Funciona com", uma frase com as abas dos capítulos (fixas no topo ao rolar) e os capítulos: Perfis, IA, Reuniões, Privacidade e Leveza, cada um com prints reais do Savanna (`telas/*.webp`), e então Do Seu Jeito, os três passos, as perguntas e o botão final. Os textos ficam em `BLOCKS`, `PRIVACY`, `LIGHT`, `YOURS`, `STEPS` e `FAQ`, no `site.py`. Cada print aparece recortado perto da parte que importa, com o zoom e o ponto fixo em `CROP`. O comportamento (tema, filme, entradas ao rolar e aba atual) fica no `site.js`.

```
python3 tools/telas.py /pasta/com/os/prints   # os PNGs de 2880 x 1800 do Savanna
python3 tools/site.py
```

Os prints saem do Savanna compilado como o `scripts/test-app.sh` faz, numa pasta de usuário temporária, em inglês, com o apple.com aberto.

As cores seguem a paleta da Apple (#fbfbfd, #1d1d1f, #0071e3 e as do escuro), com o brilho âmbar do ícone atrás do título. O botão do topo troca entre claro e escuro e guarda a escolha; sem escolha, segue o Mac.

A versão do selo "Beta" vem do `index.html` atual. Ao publicar uma versão nova para todos, mude o número ali e rode de novo. O `404.html` sai do mesmo comando.

Os botões de baixar apontam para `releases/latest/download/Savanna.dmg`, o DMG da release mais nova deste repositório, que o `scripts/publicar-versao.sh` do kite-browser cria. O `Kite.zip` da raiz fica só para os links antigos e não é mais atualizado.

## Cenas animadas

As janelas animadas do Savanna são um módulo à parte, na pasta `cenas/`, sem nada do site:

- `cenas/roteiros.json`: o que acontece em cada cena, em dados. Os passos são os mesmos do `SceneStep` das Novidades do navegador (`wait`, `move`, `click`, `on`, `off`, `type` e `hideCursor`, mais o `count` para números).
- `cenas/motor.js`: toca qualquer roteiro. Cuida do cursor, do hover, do clique, do texto e das voltas, e não conhece nenhuma cena. O formato está explicado no topo do arquivo.
- `cenas/cenas.css`: o desenho, todo dentro de `.sv`, para nenhuma classe alcançar a página em volta.
- `tools/cenas.py`: monta o HTML de cada janela e diz o que cada peça faz quando uma marca liga (`data-n`, `data-on`, `data-quando`).
- `cenas/<nome>.<en|pt>.html`: cada cena sozinha, enchendo a janela. Toca uma vez (duas com `?vezes=2`), para sem gastar mais nada e avisa com o evento `cena-fim`. É o jeito de usar uma delas no navegador, num `WKWebView`. Para uma versão nativa, o roteiro vira uma lista de `SceneStep`.

Na página, cada cena toca uma vez, quando o quadro está inteiro na tela, e para no fim com um botão de ver de novo no canto (`.replay`). Se quase sumir antes de terminar, recomeça na próxima vez que estiver inteira.

Cena nova: um desenho no `cena()`, um roteiro no `roteiros.json` e `python3 tools/site.py`. O estado é só marca, texto e número, então nunca mude nada de uma cena por fora do roteiro. Nunca use `scale`, `rotate` ou `translate` soltos no `.cur`: eles mudam a posição do cursor.

## Filme

O filme usa as mesmas janelas dos argumentos do site: o HTML do `cenas.py`, o `cenas/cenas.css` e o `cenas/motor.js`, num palco claro de 1920 x 1080 com câmera e títulos. Nada da interface é refeito à parte, então uma correção numa cena vale para o site e para o filme. Fica em `filme/`:

1. `filme.py` escreve a página, com a ordem dos atos e os textos nos dois idiomas.
2. `filme.js` é o roteiro: um ato por função, com a câmera, os títulos, a faixa dos perfis e os tempos (`ATOS`).
3. `relogio.js` troca o relógio do navegador por um que só anda quando a gravação manda, para todo quadro sair igual.
4. `gravar.js` fotografa cada quadro (60 por segundo, no dobro do tamanho) e também tira fotos soltas ou lista os cliques.
5. `trilha.py` sintetiza a música e os efeitos, com os sons no tempo do que acontece na tela, sem amostras de terceiros.
6. `montar.sh` faz tudo isso e gera o vídeo e a capa.

```
cd tools/filme
python3 filme.py pt /tmp/filme && node gravar.js /tmp/filme/filme.pt.html /tmp/filme/fotos fotos 3,9.5,28   # ver alguns quadros
for l in en pt; do ./montar.sh $l /tmp/filme; done && cp /tmp/filme/film-*.{mp4,jpg} ../..
```

Cada idioma leva uns 10 minutos num computador de 4 núcleos. Precisa de Playwright, ffmpeg, pdftocairo, numpy e da fonte Inter. Os atos se cruzam por uma fração de segundo, e as chegadas caem na batida (4,2 s mais múltiplos de 0,5).

No filme, cada bolinha dos perfis só abre quando o mouse chega perto dela (`abre`, em `filme.js`), e o som sai no quadro em que a ponta do mouse passa pelo meio dela. A faixa das bolinhas dos perfis usa as contas do `ProfileDock.swift` do kite-browser. Se o efeito mudar no app, mude a função `faixa` do `filme.js` também.

O `package.json` da pasta é dos ícones do Tabler que o `site.py` e o `docs.py` usam.

## Documentação

Uma página por assunto, em `docs/<assunto>/` (inglês) e `pt/docs/<assunto>/`, com o Começar na abertura (`docs/`). Elas e os arquivos para IAs (`llms.txt`, `llms-full.txt`, `pt/llms-full.txt` e o `.md` de cada seção) saem do `tools/docs.py`:

```
cd tools/filme && npm install
python3 tools/docs.py /caminho/do/kite-browser
```

As seções vêm de três lugares:

- `tools/docs/<idioma>/*.md`: as escritas para o site (começar, IA, atalhos, agentes, ajustes e dados).
- `Resources/Ajuda/<idioma>/*.md` do kite-browser: os artigos da Central de Ajuda, os mesmos que o app mostra e que a ferramenta `kite_help` do Servidor MCP lê.
- `Sources/Kite/Features/Features.swift` e `Resources/l10n/traducoes.tsv` do kite-browser: a lista de Recursos, com o que cada um faz e o que muda desligado.

A ordem da barra lateral fica em `NAV`, no `docs.py`. Um artigo novo da Ajuda que não está lá entra no fim de Navegação, com um aviso. Rode de novo depois de cada versão do app para a documentação acompanhar. O estilo fica em `docs.css` e o comportamento em `docs.js`: trocar de assunto sem recarregar a página, item atual, filtro e Copiar Markdown. Sem JavaScript, cada página funciona sozinha. Os links antigos (`docs/#assunto`) abrem na página certa. Depois, rode `python3 tools/seo.py` para o `sitemap.xml`.

O que está no ar saiu do kite-browser no commit `4720c73f`, a versão estável. Para mexer só no site, gere a partir dele, senão entram artigos de recursos que só o Beta tem.

## SEO, ícones e imagens de compartilhamento

O cabeçalho de todas as páginas (título, descrição, endereço canônico, hreflang, Open Graph, cartão do X, ícones e dados estruturados JSON-LD) sai do `tools/seo.py`, que o `site.py` e o `docs.py` usam. `INDEXAR = False` ali põe o noindex de volta em tudo.

```
python3 tools/seo.py                          # sitemap.xml, site.webmanifest e robots.txt
python3 tools/marca.py /caminho/do/kite-browser   # ícones e imagens de OG
```

O `marca.py` monta o `icon.svg` com as camadas do ícone do Icon Composer (`Resources/AppIcon.icon` do kite-browser), sem o vidro do macOS 26, e fotografa no Chromium do Playwright o `icon.png` (512), o `icon-192.png`, o `apple-touch-icon.png`, o `favicon.ico` e as imagens de compartilhamento de 1200 x 630 (`og-en.png`, `og-pt.png`, `og-docs-en.png` e `og-docs-pt.png`). Rode de novo quando o ícone do app mudar. Depois de publicar, mande o `sitemap.xml` no Google Search Console.

## Domínio

O site fica em `https://savannabrowser.com/`, pelo GitHub Pages com o arquivo `CNAME`. O endereço antigo (`oviniciusramosp.github.io/kite-download/`) redireciona para ele. Os endereços absolutos saem do `BASE` do `tools/seo.py`.
