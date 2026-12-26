rm -rf shots; node shoot.js sheet $1 & node shoot.js sheet $2 & wait
python - <<'P'
import glob;from PIL import Image,ImageDraw
f=sorted(glob.glob('shots/*.jpg'));n=(len(f)+1)//2
for k in range(0,len(f),10):
    q=f[k:k+10];o=Image.new('RGB',(400*5,711*((len(q)+4)//5)))
    for i,p in enumerate(q):
        m=Image.open(p).resize((400,711));ImageDraw.Draw(m).text((4,4),p[6:11],fill='white');o.paste(m,(400*(i%5),711*(i//5)))
    o.save(f'sheet{k//10}.jpg',quality=86)
P
