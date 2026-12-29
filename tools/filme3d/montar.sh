#!/bin/bash
# Monta o filme num idioma a partir dos quadros 3D: a montagem em 4 partes ao mesmo tempo, a trilha e a versão do site.
# Uso: ./montar.sh <en|pt> <pasta dos quadros> <pasta das telas> <trilha.wav> <pasta de saída>
set -e
L=$1; Q=$2; T=$3; A=$4; S=$5; cd "$(dirname "$0")"; mkdir -p "$S"
D=$(python3 -c "import json;R=json.load(open('roteiro.json'));print(sum(c['dur'] for c in R['cenas'])-R['passagem']*(len(R['cenas'])-1))")
for i in 0 1 2 3; do node compor.js $L "$Q" "$T" "$S/p$i-$L.mp4" $(python3 -c "f=lambda k:round($D*24*k/4)/24;print(f($i),f($i+1))") & P[$i]=$!; done
for i in 0 1 2 3; do wait ${P[$i]}; done
for i in 0 1 2 3; do echo "file 'p$i-$L.mp4'"; done > "$S/lista-$L.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$S/lista-$L.txt" -i "$A" -map 0:v -map 1:a -c:v libx264 -preset slow -crf ${CRF:-26} -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart "$S/film-$L.mp4"
rm "$S"/p?-$L.mp4 "$S/lista-$L.txt"
