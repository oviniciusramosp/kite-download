# Ferramentas do site

## Páginas

`index.html` (inglês) e `pt/index.html` saem do mesmo modelo:

```
cd tools/filme && npm install
python3 tools/site.py
```

O Kite que aparece dentro do MacBook não é imagem: o `demo.js` desenha o app com os textos e ícones que o `site.py` põe no JSON da página (`DEMO`, `TOUR`) e toca uma cena por recurso, só enquanto o MacBook está à vista. Para mudar uma cena, mexa na função dela em `SCENES` e no tempo em `DURS`. Os cartões numerados (`MORE`) são animações só de CSS, no fim do `style.css`. Com "Reduzir movimento" ligado no sistema, o cursor some e nada se desloca.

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
