# put.py dir n0 n1 step : street + Juan's box, soft edge, slow push-in
import sys,numpy as np; from PIL import Image,ImageFilter
def frame(d,n,N=87,zoom=.06):
    bg=Image.open(d+'/bg.png').convert('RGB'); f=Image.open(f'{d}/{n:04d}.png').convert('RGB'); x,y=map(int,open(f'{d}/{n:04d}.txt').read().split()); w,h=f.size; W,H=bg.size
    m=np.ones((h,w),np.float32); r=np.linspace(0,1,24)
    if x>0: m[:,:24]*=r
    if x+w<W: m[:,-24:]*=r[::-1]
    if y>0: m[:24]*=r[:,None]
    if y+h<H: m[-24:]*=r[::-1,None]
    bg.paste(f,(x,y),Image.fromarray((m*255).astype('uint8'))); z=1+zoom*n/N; cw,ch=W/z,H/z; cx,cy=W/2,H*.52; a,b=min(max(cx-cw/2,0),W-cw),min(max(cy-ch/2,0),H-ch); return bg.resize((W,H),Image.LANCZOS,(a,b,a+cw,b+ch))
if __name__=='__main__': frame(sys.argv[1],int(sys.argv[2])).save(sys.argv[3],quality=93)
