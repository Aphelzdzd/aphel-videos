# DRAFT_SECONDS=2 bash render.sh renders only the first 2 s, to test the whole chain
set -e; python mix.py; rm -rf frames; for i in 0 1 2 3; do node shoot.js frames $i 4 & done; wait; set +e; ls frames | wc -l
ffmpeg -v error -y -framerate 30 -i frames/%04d.jpg -i bed.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 18 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -af loudnorm=I=-14:TP=-1.2:LRA=9 -c:a aac -b:a 192k -ar 48000 -t ${DRAFT_SECONDS:-$(cat data/dur.txt)} -movflags +faststart out.mp4; ls -la out.mp4
