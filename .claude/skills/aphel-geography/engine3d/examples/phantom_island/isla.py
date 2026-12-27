# outline of the phantom island: broad north end, narrow south end (Dampier), about 178 km long; same shape for the 3D model, the ink drawing and the dashes
import math
C0=(8.72,127.27)
def isla(n=180):
    o=[]
    for i in range(n):
        a=2*math.pi*i/n; x=math.sin(a); y=math.cos(a)              # a=0 is north, clockwise
        w=.40*(1+.30*y); r=1+.045*math.sin(5*a+1)+.035*math.sin(9*a+2.2)+.025*math.sin(16*a+.5)
        px,py=w*x*r,.80*y*r; t=math.radians(12); o.append((C0[0]+py*math.cos(t)-px*math.sin(-t)*0-px*math.sin(t)*-1*0+0, C0[1]+px-py*math.sin(t)))
    return o
