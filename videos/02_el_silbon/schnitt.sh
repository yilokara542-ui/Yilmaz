#!/bin/bash
# Blender-Bilder + Hyperframes-Overlay + Ton -> fertiges TikTok (1080x1920)
set -e; cd "$(dirname "$0")"
# NUR_SCHNITT=1 behält das vorhandene Overlay
if [ -z "$NUR_SCHNITT" ]; then rm -rf bau/overlay; (cd overlay && hyperframes render . --format png-sequence --fps 24 --workers 3 --output ../bau/overlay); fi
P=$(ls bau/overlay | grep png | head -1); M=$(echo "$P" | sed -E 's/[0-9]+\.png$//'); L=$(echo "$P" | grep -oE '[0-9]+\.png$' | tr -d '.png' | wc -c); S=$(echo "$P" | grep -oE '[0-9]+\.png$' | grep -oE '^[0-9]+' | sed 's/^0*//'); 
ffmpeg -v error -y -framerate 24 -i ${BILDER:-bau/bilder}/%05d.png -framerate 24 -start_number ${S:-0} -i "bau/overlay/${M}%0$((L-1))d.png" -i bau/ton.wav -filter_complex "[0]scale=1080:1920:flags=lanczos,vignette=PI/10,eq=contrast=1.03:saturation=1.06:gamma=1.07[b];[b][1]overlay=format=auto,format=yuv420p[v]" -map "[v]" -map 2:a -c:v libx264 -preset slow -crf 16 -profile:v high -r 24 -c:a aac -b:a 256k -ar 48000 -movflags +faststart -shortest "Otto_01_El_Silbon.mp4"
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration -of csv=p=0 Otto_01_El_Silbon.mp4
