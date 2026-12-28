from shapely.ops import unary_union
U=lambda *n:unary_union([PR[x].buffer(.012) for x in n])
north=U('Tarlac','Pangasinan','Pampanga','Nueva Ecija','Isabela','Cagayan','Zambales','Benguet','La Union','Aurora','Ilocos Norte','Ilocos Sur','Nueva Vizcaya')
south=U('Batangas','Laguna','Quezon');cav=U('Cavite');bic=U('Albay','Camarines Norte','Camarines Sur','Sorsogon')
YE,BL,GR=(255,200,30),(60,150,255),(50,205,110)
patch('A',3,3,-180,-84,179.999,84,512,0)
patch('B',7,7,107,-2,131,23,560,90)
patch('C',9,8,113.7,4.1,127.5,21.7,640,110,[('ZN',north,None,YE),('ZU',south,None,BL),('ZG',cav,None,GR),('ZK',bic,None,YE)])
patch('M',12,11,120.7,14.2,121.4,14.95,360,220)
# Bicol belongs to all three: turn its colour into three stripes
a=np.asarray(Image.open('data/ZK.png')).astype(np.float32).copy();yy,xx=np.mgrid[:a.shape[0],:a.shape[1]]
s=((xx+yy)//46)%3;c=np.array([YE,BL,GR],np.float32)[s];l=a[...,:3].sum(-1,keepdims=True)/sum(YE);a[...,:3]=np.where((a[...,2:3]>105)&(a[...,0:1]>225),a[...,:3],np.clip(c*l,0,255));Image.fromarray(a.astype(np.uint8),'RGBA').save('data/ZK.png')
