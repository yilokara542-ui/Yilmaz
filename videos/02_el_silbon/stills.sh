# Kontaktbogen: je Einstellung Bilder bei Anteil $1 (z. B. "0.5"), vier Prozesse parallel
Z=$1; A=$2; FR=${3:-.5}; rm -rf $Z; mkdir -p $Z
python3 - "$FR" > $Z/liste <<'P'
import json,sys
s=json.load(open('bau/schnitte.json'));e=json.load(open('bau/zeitplan.json'))['ende'];fr=[float(x) for x in sys.argv[1].split()];t=[]
for i,(a,n) in enumerate(s):
    b=s[i+1][0] if i+1<len(s) else e
    t+=[round(round((a+(b-a)*f)*24)/24,4) for f in fr]
for k in range(4): print(','.join(map(str,t[k::4])))
P
i=0; while read l; do timeout 170 blender -b --factory-startup -P film.py -- bilder $Z $l > $Z/log$i 2>&1 & i=$((i+1)); done < $Z/liste; wait
grep -hE "Error|line [0-9]" $Z/log* | sort | uniq -c | tail -8; grep -h BILD $Z/log* | awk '{s+=$4} END {print NR" Bilder, Mittel", s/NR}'
$A - $Z <<'P'
import sys,glob
from PIL import Image,ImageDraw
Z=sys.argv[1];f=sorted(glob.glob(Z+'/*.png'));n=10;w,h=198,352;o=Image.new('RGB',(n*w,-(-len(f)//n)*h))
for i,p in enumerate(f):
    im=Image.open(p).convert('RGB').resize((w,h));ImageDraw.Draw(im).text((4,4),'%.2f'%(int(p[-9:-4])/24),fill='white');o.paste(im,(i%n*w,i//n*h))
o.save(Z+'/bogen.jpg',quality=90)
P
