#!/bin/bash
# Gera o filme inteiro num idioma: a página, a trilha, a gravação em 4 partes ao mesmo tempo, a montagem e a capa.
# Uso: ./montar.sh <en|pt> <pasta de saída>     (precisa de playwright, numpy, ffmpeg, pdftocairo e da fonte Inter)
set -e
L=$1; mkdir -p "$2"; S=$(cd "$2" && pwd); cd "$(dirname "$0")"; F=$S/filme.$L.html
python3 filme.py $L "$S"; node gravar.js "$F" "$S/ev-$L.json" eventos; python3 trilha.py "$S/ev-$L.json" "$S/trilha-$L.wav"
D=$(python3 -c "import json;print(json.load(open('$S/ev-$L.json'))['duracao'])")
for i in 0 1 2 3; do node gravar.js "$F" "$S/p$i-$L.mp4" $(python3 -c "f=lambda k:round($D*60*k/4)/60;print(f($i),f($i+1))") & P[$i]=$!; done
for i in 0 1 2 3; do wait ${P[$i]}; done
for i in 0 1 2 3; do echo "file 'p$i-$L.mp4'"; done > "$S/lista-$L.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$S/lista-$L.txt" -i "$S/trilha-$L.wav" -map 0:v -map 1:a -af loudnorm=I=-16:TP=-1.5 -ar 48000 -c:v libx264 -preset slow -crf ${CRF:-23} -pix_fmt yuv420p \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k -movflags +faststart -shortest "$S/film-$L.mp4"
ffmpeg -v error -y -ss 6.6 -i "$S/film-$L.mp4" -frames:v 1 -q:v 3 "$S/film-$L.jpg"
rm "$S"/p?-$L.mp4 "$S/lista-$L.txt"
