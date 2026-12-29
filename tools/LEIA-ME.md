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

Um filme por idioma, com narração, trilha e efeitos. Ele mostra a IA fazendo coisas, e não só conversando: reserva uma mesa na página, muda o código do que você aponta, organiza as abas e tira as suas tarefas da reunião. O fundo é claro do começo ao fim, o ícone é o PNG do macOS (nunca redesenhado) e, no zoom, a interface ocupa o quadro inteiro.

- `filme/roteiro.json`: as falas nos dois idiomas, a ordem das cenas e a batida. Para mudar o texto, mude aqui.
- `filme/voz.py`: grava `voz/<idioma>/<fala>.wav` com a voz do HeyGen. As falas prontas ficam no repositório.
- `filme/tempos.js`: tira os tempos da duração de cada fala. A animação segue a voz, então cada idioma tem o seu ritmo.
- `filme/filme.js` e `filme.css`: as cenas. As janelas do Savanna (`janelas.py`) usam `pecas.py` e `pecas.css`, uma cópia das cenas do site de quando o filme foi desenhado, para uma mudança no site não mexer nele. O restaurante e o site da luminária são inventados.
- `filme/trilha.py`: a trilha e os efeitos, sintetizados sem amostras de terceiros, com a narração por cima.

```
cd tools/filme && npm install
./gerar.sh pt && ./gerar.sh en     # film-*.mp4, film-*.jpg e film-*.vtt na raiz do site
node render.js pt --quadros /tmp/quadros 3,14,36   # só esses segundos, para conferir
```

Quando o filme mudar, suba o `?v=` dele no `site.py`, para o navegador não mostrar o antigo.

Os ícones do Tabler do `site.py` e do `docs.py` também vêm do `node_modules` desta pasta.

### Filme em 3D

Uma versão em 3D, que saiu do site, fica em `filme3d/`. A história é um dia na savana: cada argumento do Savanna é uma cena, com a cor e a luz dela. O texto, a ordem e a duração estão no `roteiro.json`.

1. `cenas3d.py` desenha e renderiza cada cena no Blender (Cycles, só com o processador). As janelas saem com um buraco no lugar da tela, então um render só serve para os dois idiomas.
2. `telas.js` grava os módulos das cenas do site (`cenas/`), em inglês e português, para entrarem nesses buracos.
3. `trilha.py` sintetiza a música e os efeitos no tempo do roteiro, sem amostras de terceiros.
4. `montar.sh` junta tudo com os títulos e gera o vídeo do site.

```
cd tools/filme3d && npm install
pip install bpy==5.3.1 numpy
node telas.js /tmp/filme-ui
for c in firula savanna motor ia memoria dia meet bolinhas perfis depois pedir fim; do python3 cenas3d.py $c /tmp/quadros - 1280 8; done
python3 trilha.py /tmp/trilha.wav
for l in en pt; do ./montar.sh $l /tmp/quadros /tmp/filme-ui /tmp/trilha.wav /tmp/filme; done
cp /tmp/filme/film-*.mp4 ../..
for l in en pt; do ffmpeg -y -ss 8.4 -i /tmp/filme/film-$l.mp4 -frames:v 1 -q:v 3 ../../film-$l.jpg; done   # a imagem de capa
```

O render leva umas 3 horas num computador de 4 núcleos e continua de onde parou. Para mudar um texto, basta rodar o `montar.sh`. Para ver só alguns quadros, passe os números no lugar do `-` e use `compor.js` com `--foto`. A duração de cada cena está no `roteiro.json` e no `cenas3d.py`, e as duas precisam bater.

A faixa das bolinhas dos perfis usa as contas do `ProfileDock.swift` do kite-browser. Se o efeito mudar no app, mude a função `faixa` também.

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
