rm -rf frames; for i in 0 1 2 3; do node shoot.js frames $i 4 & done; wait; ls frames | wc -l
ffmpeg -v error -y -framerate 30 -i frames/%04d.jpg -i bed.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 18 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -af loudnorm=I=-15:TP=-1.2:LRA=9 -c:a aac -b:a 192k -ar 48000 -t 30.91 -movflags +faststart sample3d.mp4; ls -la sample3d.mp4
