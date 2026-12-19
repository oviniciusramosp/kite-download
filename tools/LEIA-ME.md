# Ferramentas do site

## Páginas

`index.html` (inglês) e `pt/index.html` saem do mesmo modelo:

```
cd tools/filme && npm install
python3 tools/site.py
```

A versão do selo "Beta" vem do `index.html` atual. Ao trocar o `Kite.zip`, mude o número ali e rode de novo.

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

## Domínio

O site fica em `https://savannabrowser.com/`, pelo GitHub Pages com o arquivo `CNAME`. O endereço antigo (`oviniciusramosp.github.io/kite-download/`) redireciona para ele. Os endereços absolutos saem do `BASE` do `tools/docs.py`.
