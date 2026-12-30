# close-up maps used by this video: N, KE (Kennon Road), HB. Run each block after prep1.py and photo.py (see sm_seaside / dorm prep).
patch('N',11,10,119.7,15.55,121.5,17.35,520,130)
json.dump(meta,open('data/meta.json','w'))
photo('KE',14,12,120.40,16.14,120.70,16.50,420,220,soft=6,k=2.2,minpx=10**12)
h=np.fromfile('data/KE.bin','<f4')*.42; h.astype('<f4').tofile('data/KE.bin'); print(h.max())
json.dump(meta,open('data/meta.json','w'))
photo('HB',13,12,120.44,16.26,120.76,16.56,420,160,soft=6,k=2.0,minpx=10**12)
m=meta['HB'];h=np.fromfile('data/HB.bin','<f4').reshape(m['gh'],m['gw']); h=np.clip(h-1480,0,None)*.42
xs=np.linspace(120.44,120.76,m['gw'])[None];ys=np.linspace(16.56,16.26,m['gh'])[:,None]
d=np.maximum(np.abs(xs-120.5928)/.0308,np.abs(ys-16.4125)/.0255); h*=np.clip((d-1.0)/.5,0,1); print(h.max()); h.astype('<f4').tofile('data/HB.bin')
json.dump(meta,open('data/meta.json','w'))
# KE heights are then multiplied by .5; N heights fall to .21 around the Kennon box so the edges meet
