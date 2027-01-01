#!/bin/bash
# Alle Bilder in 1080x1920, vier Prozesse, jederzeit fortsetzbar: bash studio/rendern.sh FOLGE
export FOLGE=$(realpath "$1"); mkdir -p $FOLGE/bau/bilder $FOLGE/bau/log; N=$(python3 -c "import json;p=json.load(open('$FOLGE/bau/zeitplan.json'));print(round(p['ende']*p['fps']))")
seq 0 45 $((N-1)) | xargs -P 4 -I{} sh -c 'e=$(({}+45)); [ $e -gt '$N' ] && e='$N'; blender -b --factory-startup -P $FOLGE/film.py -- film $FOLGE/bau/bilder {} $e > $FOLGE/bau/log/{}.txt 2>&1'
echo "$(ls $FOLGE/bau/bilder/0*.png | wc -l) von $N Bildern"
