import os
f=os.listdir('/input')[0]
t=open('/input/'+f).read().split()
o=[]
i=1
for _ in range(int(t[0])):
 R,C=map(int,t[i:i+2]);i+=2
 w=C+1
 g='#'*w+'#'.join(t[i:i+R])+'#'*w;i+=R
 d={g.index('S'):0};q=[*d]
 for p in q:
  for n in p-1,p+1,p-w,p+w:
   if g[n]!='#'and n not in d:d[n]=d[p]+1;q+=n,
 o+=d.get(g.index('E'),-1),
open('/output/'+f[:-2]+'out','w').write('\n'.join(map(str,o)))
