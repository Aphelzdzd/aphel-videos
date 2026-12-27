from shapely.ops import unary_union as UU
pick=lambda L:UU([g for n,g in PR.items() if n.lower() in L])
patch('A',3,3,-180,-84,179.999,84,512,0)
patch('B',7,7,107,-2,129,16,560,90)
patch('N',10,9,121.3,8.9,124.1,12.3,480,120,[('pn',pick(['aklan','antique','capiz','iloilo']),None,(255,190,40))])
