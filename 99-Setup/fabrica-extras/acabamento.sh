#!/bin/bash
# uso: acabamento.sh reel.mp4 saida.mp4 logo_ini logo_fim musica.m4a musica_inicio
set -e
R=$1; O=$2; LI=$3; LF=$4; M=$5; MS=$6
F=${FABRICA:-$HOME/fabrica-de-conteudo}
L=$F/marca/logo        # selo.png (círculo 180px) e fim.mp4 (cartão final 2,6 s)
C=$L
T=$(mktemp -d)
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $R)
# 1) selo da logo que entra com pop no nome dele
ffmpeg -nostdin -v error -y -i $R -loop 1 -i $L/selo.png -filter_complex "\
[1:v]format=rgba,scale=w='if(lt(t-$LI,0.25),260*max(0.01,(t-$LI)/0.25)*1.1,260)':h=-1:eval=frame,fade=t=in:st=$LI:d=0.15:alpha=1,fade=t=out:st=$(python3 -c "print($LF-0.3)"):d=0.3:alpha=1[s];\
[0:v][s]overlay=(W-w)/2:150:enable='between(t,$LI,$LF)':shortest=1[v]" -map "[v]" -map 0:a -c:v libx264 -preset medium -crf 17 -c:a pcm_s16le $T/a.mov
# 2) cartão final da logo
ffmpeg -nostdin -v error -y -i $T/a.mov -i $C/fim.mp4 -f lavfi -t 2.6 -i anullsrc=r=48000:cl=stereo -filter_complex \
"[0:v]fps=30,format=yuv420p[v0];[1:v]fps=30,format=yuv420p[v1];[0:a]aresample=48000,aformat=channel_layouts=stereo[a0];[v0][a0][v1][2:a]concat=n=2:v=1:a=1[v][a]" \
-map "[v]" -map "[a]" -c:v libx264 -preset medium -crf 17 -c:a pcm_s16le $T/b.mov
TOT=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $T/b.mov)
# 3) trilha: alta, abaixa quando ele fala, sobe no final e some
ffmpeg -nostdin -v error -y -i $T/b.mov -ss $MS -i $M -filter_complex "\
[1:a]atrim=0:$TOT,asetpts=PTS-STARTPTS,loudnorm=I=-15:TP=-2,aresample=48000,afade=t=out:st=$(python3 -c "print($TOT-1.2)"):d=1.2[m];\
[0:a]asplit=2[voz][sc];\
[m][sc]sidechaincompress=threshold=0.04:ratio=5:attack=20:release=300:makeup=1[md];\
[voz][md]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1:LRA=11[a]" \
-map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -movflags +faststart $O
rm -rf $T
echo OK $O $(ffprobe -v error -show_entries format=duration -of csv=p=0 $O)
