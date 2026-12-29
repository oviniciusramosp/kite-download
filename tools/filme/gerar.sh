#!/bin/bash
# Gera o filme de um idioma e põe na raiz do site: vídeo, capa e legendas. Uso: ./gerar.sh <en|pt>
set -euo pipefail
cd "$(dirname "$0")"
l=$1; site=../..; tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
node render.js "$l" "$tmp/mudo.mp4" 60 4
node render.js "$l" --sons "$tmp/sons.json"
python3 trilha.py "$l" "$tmp/sons.json" "$tmp/som.wav"
ffmpeg -y -v error -i "$tmp/mudo.mp4" -i "$tmp/som.wav" -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart "$site/film-$l.mp4"
# A capa: o ícone com o nome, no fim da cena da marca.
capa=$(node -p "const c = require('./tempos')('$l').cenas.marca; (c.b - .9).toFixed(2)")
ffmpeg -y -v error -ss "$capa" -i "$tmp/mudo.mp4" -frames:v 1 -q:v 3 "$site/film-$l.jpg"
node legendas.js "$l" > "$site/film-$l.vtt"
ls -la "$site"/film-"$l".*
