# bash check.sh : size, length, sound peak, black/frozen parts, and final.jpg (one frame per second) of out.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames -show_entries format=duration,size -of csv=p=0 out.mp4 | tr '\n' ' '; echo; echo want $(cat data/dur.txt) s
ffmpeg -v info -i out.mp4 -vf "blackdetect=d=0.2:pix_th=0.05,freezedetect=n=0.0005:d=0.7" -af volumedetect -f null - 2>&1 | grep -E "black_start|freeze_start|max_volume|mean_volume"
ffmpeg -v error -y -i out.mp4 -vf "fps=1,scale=200:-1,tile=11x4" -frames:v 1 final.jpg; echo done
