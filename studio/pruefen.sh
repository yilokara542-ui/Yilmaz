#!/bin/bash
# Prüft die Regie vor dem Rendern: bash studio/pruefen.sh FOLGE
export FOLGE=$(realpath "$1"); D=$(dirname "$0"); mkdir -p $FOLGE/bau/bewegung; N=$(python3 -c "import json;p=json.load(open('$FOLGE/bau/zeitplan.json'));print(round(p['ende']*p['fps']))"); Q=$(((N+3)/4))
(blender -b --factory-startup -P $FOLGE/film.py -- plan x > $FOLGE/bau/plan.log 2>&1) & for i in 0 1 2 3; do e=$((i*Q+Q)); [ $e -gt $N ] && e=$N; (blender -b --factory-startup -P $FOLGE/film.py -- bewegung $FOLGE/bau/bewegung $((i*Q)) $e > $FOLGE/bau/bew$i.log 2>&1) & done; wait
grep -hE "^[A-Za-z]*Error|in s_" $FOLGE/bau/plan.log $FOLGE/bau/bew?.log | grep -vE "EGL|Not freed" | sort | uniq -c; python3 $D/qualitaet.py $FOLGE
