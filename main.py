from glob import*
f,=glob('/input/*')
l=iter(open(f).read().split())
o=[]
for _ in range(int(next(l))):
 R=int(next(l));w=int(next(l))+1
 g='#'.join(next(l)for _ in range(R))
 d={g.index('S'):0};q=[*d]
 for p in q:
  for n in(p+1,p-1,p+w,p-w):
   if 0<=n<len(g)and g[n]!='#'and n not in d:d[n]=d[p]+1;q+=n,
 o+=str(d.get(g.index('E'),-1)),
open('/output/'+f[7:-2]+'out','w').write('\n'.join(o))
