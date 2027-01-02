#!/bin/bash
# Schnittliste mit Kameradaten, vier Prozesse: bash studio/plan.sh FOLGE
export FOLGE=$(realpath "$1"); for i in 0 1 2 3; do blender -b --factory-startup -P $FOLGE/film.py -- plan x $i/4 > $FOLGE/bau/plan$i.log 2>&1 & done; wait
grep -hE "^[A-Za-z]*Error|in s_" $FOLGE/bau/plan?.log | grep -vE "EGL|Not freed" | sort | uniq -c
python3 -c "
import json,sys
F=sys.argv[1]+'/bau/';json.dump(sorted((x for i in range(4) for x in json.load(open(F+f'schnitte_{i}.json'))),key=lambda x:x['a']),open(F+'schnitte.json','w'))" $FOLGE
