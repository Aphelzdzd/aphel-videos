timeout ${4:-100} v/bin/python ny.py $1 $2 $3 2>&1 | grep -v "^Fra\|^$\|^ *[0-9:.]* *render.*Sample" | tail -12; python3 -c "
from PIL import Image
r=Image.open('r.png');b=Image.new('RGBA',r.size,(247,190,32,255));b.alpha_composite(r);b.convert('RGB').save('s/r.jpg')"
