#!/bin/bash
# Builds assets/mix.m4a: voiceover + ambience + sound effects, loudness-normalised for TikTok.
set -e
cd "$(dirname "$0")/assets"
VO=4.2
d() { python3 -c "print(int(round(($1)*1000)))"; }   # seconds -> ms
ffmpeg -v error -y \
 -i vo_take1.mp3 -stream_loop 3 -i sfx_amb4.mp3 -i sfx_roulette3.mp3 \
 -i sfx_light1.mp3 -i sfx_light2.mp3 -i sfx_light3.mp3 -i sfx_light1.mp3 -i sfx_light2.mp3 -i sfx_light3.mp3 \
 -i sfx_heels4.mp3 -i sfx_heels4.mp3 \
 -i sfx_sting2.mp3 -i sfx_sting1.mp3 -i sfx_sting3.mp3 -i sfx_sting4.mp3 \
 -filter_complex "
 [0]volume=14dB,adelay=$(d $VO)|$(d $VO)[vo];
 [1]atrim=0:80,volume='if(lt(t,54),1,if(lt(t,59.7),0.18,0.7))':eval=frame,afade=t=in:d=1.5,adelay=$(d 3.9)|$(d 3.9),volume=6dB[amb];
 [2]volume=2dB,adelay=$(d 0.7)|$(d 0.7)[rou];
 [3]atrim=4.08:7.5,asetpts=PTS-STARTPTS,volume=4dB,adelay=$(d $VO+23.92)|$(d $VO+23.92)[l5];
 [4]atrim=3.85:6.5,asetpts=PTS-STARTPTS,volume=4dB,adelay=$(d $VO+37.64-0.4)|$(d $VO+37.64-0.4)[l4];
 [5]atrim=6.6:9,asetpts=PTS-STARTPTS,volume=4dB,adelay=$(d $VO+47.32-0.4)|$(d $VO+47.32-0.4)[l3];
 [6]atrim=5.6:8,asetpts=PTS-STARTPTS,volume=4dB,adelay=$(d $VO+52.52-0.4)|$(d $VO+52.52-0.4)[l2];
 [7]atrim=3.85:6.5,asetpts=PTS-STARTPTS,volume=4dB,adelay=$(d $VO+53.28-0.4)|$(d $VO+53.28-0.4)[l1];
 [8]atrim=6.6:9,asetpts=PTS-STARTPTS,volume=6dB,adelay=$(d $VO+54.2-0.4)|$(d $VO+54.2-0.4)[l0];
 [9]atrim=0:11.4,asetpts=PTS-STARTPTS,afade=t=out:st=10.4:d=1,volume=8dB,adelay=$(d $VO+29.3)|$(d $VO+29.3)[h1];
 [10]atrim=0:5.9,asetpts=PTS-STARTPTS,volume=10dB,adelay=$(d $VO+49.95)|$(d $VO+49.95)[h2];
 [11]volume=-6dB,adelay=$(d $VO+39.9)|$(d $VO+39.9)[s1];
 [12]volume=-1dB,adelay=$(d $VO+59.76)|$(d $VO+59.76)[s2];
 [13]volume=0dB,adelay=$(d $VO+65.9)|$(d $VO+65.9)[s3];
 [14]volume=0dB,adelay=$(d $VO+74.5)|$(d $VO+74.5)[s4];
 [vo][amb][rou][l5][l4][l3][l2][l1][l0][h1][h2][s1][s2][s3][s4]amix=inputs=15:normalize=0:duration=longest,
 atrim=0:82.4,afade=t=out:st=81.95:d=0.4,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[out]" \
 -map "[out]" -c:a aac -b:a 192k mix.m4a
echo done
