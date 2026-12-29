rm -rf fr frames all; mkdir fr; date
for i in 0 1; do node shoot.js frames $i 2 & done; for i in 0 1; do node fshoot.js fr $i 2 & done; wait; date
python3 join.py; python3 mix.py
ffmpeg -v error -y -framerate 30 -i all/%04d.jpg -i bed.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 19 -maxrate 10M -bufsize 20M -pix_fmt yuv420p -af loudnorm=I=-14:TP=-1.2:LRA=9 -c:a aac -b:a 192k -ar 48000 -t 44.4 -movflags +faststart out.mp4; date; bash check.sh; echo ALLDONE
