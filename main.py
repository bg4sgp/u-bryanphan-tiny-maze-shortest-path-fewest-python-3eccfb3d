import os
g=lambda x:os.getenv(f'MAKEFUN_{x}_DIR','/'+x.lower())
i=g('INPUT');o=g('OUTPUT');f=os.listdir(i)[0]
t=iter(open(i+'/'+f).read().split());n=lambda:int(next(t));r=''
for _ in[0]*n():
 R,w=n(),n();u=w+1;g='#'.join(next(t)for _ in[0]*R)+'#'*u;s={g.index('S')};v=s;e=g.index('E');d=0
 while s and e not in s:s={q for p in s for x in(1,-1,u,-u)if(q:=p+x)not in v and g[q]!='#'};v|=s;d+=1
 r+=f'{d*(e in s)or-1}\n'
open(o+'/'+f[:-2]+'out','w').write(r)
