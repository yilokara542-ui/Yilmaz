#!/bin/bash
# Kontaktbogen: bash studio/stills.sh FOLGE ZIEL "0.5" [PYTHON]  – Bilder bei diesen Anteilen jeder Einstellung, oder "t:1.2,3.4" für feste Zeiten
F=$(realpath "$1"); Z=$2; PY=${4:-python3}; mkdir -p $Z/alt; mv $Z/*.png $Z/alt/ 2>/dev/null
python3 - "$F" "$3" > $Z/liste <<'P'
import json,sys
F,fr=sys.argv[1:3];s=json.load(open(F+'/bau/schnitte.json'));p=json.load(open(F+'/bau/zeitplan.json'))['fps']
t=[float(x) for x in fr[2:].split(',')] if fr.startswith('t:') else [q['a']+(q['e']-q['a'])*float(f) for q in s for f in fr.split()]
t=[round(x*p)/p for x in t]
for k in range(4): print(','.join('%.4f'%x for x in t[k::4]))
P
i=0; while read l; do [ -n "$l" ] && (FOLGE=$F timeout 230 blender -b --factory-startup -P $F/film.py -- bilder $Z $l > $Z/log$i 2>&1) & i=$((i+1)); done < $Z/liste; wait
grep -hE "^[A-Za-z]*Error|line [0-9]+, in s_" $Z/log* | grep -v EGL | sort | uniq -c | tail; $PY - $Z $F <<'P'
import sys,glob,json
from PIL import Image,ImageDraw
Z,F=sys.argv[1:3];f=sorted(glob.glob(Z+'/*.png'));p=json.load(open(F+'/bau/zeitplan.json'))['fps'];s=json.load(open(F+'/bau/schnitte.json'));n=10;w,h=196,348;o=Image.new('RGB',(n*w,-(-len(f)//n)*h))
for i,q in enumerate(f):
    t=int(q[-9:-4])/p;nm=[x['name'] for x in s if x['a']<=t+.001][-1];im=Image.open(q).convert('RGB').resize((w,h));ImageDraw.Draw(im).text((4,4),'%.2f %s'%(t,nm),fill='white');o.paste(im,(i%n*w,i//n*h))
o.save(Z+'/bogen.jpg',quality=90);print(len(f),'Bilder')
P
