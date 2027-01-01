#!/bin/bash
# Rendert alle Bilder in Paketen, vier Prozesse parallel. Fertige Bilder werden übersprungen.
cd "$(dirname "$0")"; N=$(python3 -c "import json,math;p=json.load(open('bau/zeitplan.json'));print(math.ceil(p['ende']*p['fps']))")
seq 0 48 $((N-1)) | xargs -P 4 -I{} sh -c 'e=$(({}+48)); [ $e -gt '$N' ] && e='$N'; blender -b --factory-startup -P film.py -- film bau/bilder {} $e > bau/log_{}.txt 2>&1'
ls bau/bilder/0*.png | wc -l
