patch('A',3,3,-180,-84,179.999,84,512,0)
patch('B',7,7,107,-2,129,24,560,90)
patch('P',9,9,117.6,5.4,126.9,19.3,560,130)
exec(open('photo.py').read())
P=json.load(open('places.json'))
# wide area: real mountains, flat close to each street
def area(n,box,L,half=.045):
    patch(n,12,10,*box,360,400)
    m=meta[n]; gw,gh=m['gw'],m['gh']; h=np.fromfile(f'data/{n}.bin','<f4').reshape(gh,gw); lo=box[0]+(box[2]-box[0])*np.arange(gw)/(gw-1); la=box[3]-(box[3]-box[1])*np.arange(gh)/(gh-1); LO,LA=np.meshgrid(lo,la)
    ref=np.median([h[np.argmin(abs(la-P[k][0])),np.argmin(abs(lo-P[k][1]))] for k in L]); e0=h.copy(); h=np.maximum(0,h-ref)
    for k in L:
        r=np.maximum(abs(LA-P[k][0]),abs(LO-P[k][1])); u=np.clip((r-half*1.15)/(half*1.6),0,1); h=h*(u*u*(3-2*u))
    b=np.minimum(np.minimum(LO-box[0],box[2]-LO),np.minimum(LA-box[1],box[3]-LA)); b=np.clip((b-m['mg'])/.07,0,1); b=b*b*(3-2*b); h=np.where(e0<0,np.minimum(e0,0)*(h>=0),e0*(1-b)+h*b)
    h.astype('<f4').tofile(f'data/{n}.bin')
area('M1',(120.55,13.88,121.80,15.05),['teka','paramdam','pakiusap','manahimik','liko','tsis','dito'])
area('M2',(125.22,6.78,126.05,7.65),['walang','whiz'])
area('M3',(122.88,13.65,123.65,14.38),['batugan'])
