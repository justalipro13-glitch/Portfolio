#!/bin/bash
# coupe_voix.sh source.mp4 debut fin NOM  -> audio/voix_dialogues/NOM.wav (passe-haut, fondus, loudnorm -16)
d=$(python3 -c "print(round($3-$2,3))"); o=$(python3 -c "print(round($3-$2-0.12,3))")
ffmpeg -v error -y -i "$1" -af "atrim=$2:$3,asetpts=PTS-STARTPTS,highpass=f=70,afade=t=in:d=0.05,afade=t=out:st=$o:d=0.12,loudnorm=I=-16:TP=-2" -ar 48000 audio/voix_dialogues/$4.wav
echo "$4 $d"
