patch('A',3,3,-180,-84,179.999,84,512,0)
patch('B',7,7,107,-2,129,20,560,90)
exec(open('photo.py').read())
photo('M',10,10,122.9,11.7,125.2,13.9,500,380,soft=2,bg=-.02,tmax=9,minpx=80,k=2.2)
photo('N',13,12,123.86,12.52,124.22,12.92,640,160,soft=3,bg=-.02,tmax=6,minpx=2500,k=2.0)
for n_,f_ in (('N',.42),('M',.42)):
    h_=np.fromfile(f'data/{n_}.bin','<f4')*f_; h_.astype('<f4').tofile(f'data/{n_}.bin')
