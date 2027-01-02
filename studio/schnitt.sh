#!/bin/bash
# Bilder + Hyperframes-Overlay + Ton -> MP4:  bash studio/schnitt.sh FOLGE AUSGABE.mp4     (NUR_SCHNITT=1 behält das Overlay, BILDER=Ordner)
set -e; F=$(realpath "$1"); O=$F/bau/overlay_$(date +%s)
if [ -z "$NUR_SCHNITT" ]; then (cd $F/overlay && hyperframes render . --format png-sequence --fps 30 --workers 3 --output $O); echo $O > $F/bau/overlay_pfad; fi; O=$(cat $F/bau/overlay_pfad)
P=$(ls $O | grep png | head -1); M=$(echo "$P" | sed -E 's/[0-9]+\.png$//'); Z=$(echo "$P" | grep -oE '[0-9]+\.png$' | grep -oE '^[0-9]+'); S=$((10#$Z))
ffmpeg -v error -y -framerate 30 -i ${BILDER:-$F/bau/bilder}/%05d.png -framerate 30 -start_number $S -i "$O/${M}%0${#Z}d.png" -i $F/bau/ton.wav -filter_complex "[0]vignette=PI/12,eq=contrast=1.03:saturation=1.05:gamma=1.10[b];[b][1]overlay=format=auto,format=yuv420p[v]" -map "[v]" -map 2:a -c:v libx264 -preset medium -crf 18 -maxrate 6M -bufsize 12M -profile:v high -r 30 -c:a aac -b:a 256k -ar 48000 -movflags +faststart -shortest "$F/$2"
