patch('A',3,3,-180,-84,179.999,84,512,0)
patch('B',7,7,107,-2,129,20,560,90)
exec(open('photo.py').read())
photo('M',10,10,119.2,11.1,121.3,13.0,500,240,soft=2,bg=-.02,tmax=9,minpx=60,k=2)
photo('N',14,13,120.10,11.79,120.36,12.03,700,160,soft=4,bg=-.02,tmax=9,minpx=120,k=1.6)
for n_,f_ in (('N',.30),('M',.30)):
    h_=np.fromfile(f'data/{n_}.bin','<f4')*f_; h_.astype('<f4').tofile(f'data/{n_}.bin')
