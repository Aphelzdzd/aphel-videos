# close maps show land only: the sea stays that of the country map
import json;src=open('/home/user/aphel-videos/.claude/skills/aphel-geography/engine3d/prep.py').read();exec(src[:src.index("exec(open('patches.py')")].replace("patch('A'","#"))
from scipy.ndimage import gaussian_filter as gf,binary_dilation,label
m=json.load(open('data/meta.json'))
for n in 'MN':
    q=m[n];e=elev(mosaic('ele',11,*q['box']));L=e>0.5;lb,k=label(~L);sz=np.bincount(lb.ravel());sea=(~L)&(sz[lb]>60000);land=~sea
    a=gf(binary_dilation(land,iterations=3).astype(np.float32),2.5);H,W=a.shape;fe=520;yy=np.minimum(np.arange(H),np.arange(H)[::-1])/fe;xx=np.minimum(np.arange(W),np.arange(W)[::-1])/fe;f=np.clip(np.minimum(yy[:,None],xx[None]),0,1);f=f*f*(3-2*f)
    Image.fromarray((np.clip(a,0,1)*f*255).astype(np.uint8)).resize((W//2,H//2),Image.LANCZOS).save(f'data/{n}_a.png');print(n,sea.mean())
