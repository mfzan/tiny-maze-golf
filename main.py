import glob;f=glob.glob('/input/*')[0];t=open(f).read().split()[1:];r=open(f'/output/{f[7:-2]}out','w')
while t:
 R,w=map(int,t[:2]);w+=1;g='#'*w+'#'.join(t[2:2+R])+'#'*w;t=t[2+R:];d={g.index('S'):0};q=[*d]
 for p in q:
  for n in p-1,p+1,p-w,p+w:
   if g[n]!='#'and n not in d:d[n]=d[p]+1;q+=n,
 print(d.get(g.index('E'),-1),file=r)