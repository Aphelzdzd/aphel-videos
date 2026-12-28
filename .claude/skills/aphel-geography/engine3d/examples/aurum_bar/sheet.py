import sys,glob
from PIL import Image
L=sorted(glob.glob(sys.argv[1]));n=int(sys.argv[2]);o=Image.new('RGB',(330*n,587*((len(L)+n-1)//n)))
for i,p in enumerate(L):o.paste(Image.open(p).resize((330,587)),(i%n*330,i//n*587))
o.save('sheet.jpg')
