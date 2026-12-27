#!/bin/bash
# Prüfbogen: 2 Bilder je Szene, 3 Browser parallel. Aufruf im Videoordner: pruefbogen.sh NEUER_AUSGABEORDNER
set -e; O="${1:?Ausgabeordner fehlt}"; mkdir -p "$O/p0" "$O/p1" "$O/p2"; D=$(dirname "$(readlink -f "$0")"); k=0
while read -r l; do node "$D/shots.js" "$PWD/index.html" "$O/p$k" "$l" & k=$((k+1)); done < <(python3 -c "
import json;t=[f'{a+(b-a)*f:.2f}' for i,a,b in json.load(open('assets/scenes.json')) for f in (.4,.93)];n=-(-len(t)//3)
for k in range(3): print(','.join(t[k*n:(k+1)*n]))")
wait; for k in 0 1 2; do ffmpeg -y -v error -i "$O/p$k/%03d.png" -frames:v 1 -vf "scale=290:-1,tile=9x4" "$O/c$k.jpg" & done; wait
