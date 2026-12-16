import os,glob;I,O=[os.getenv('MAKEFUN_'+x+'_DIR','/'+x.lower())for x in('INPUT','OUTPUT')]
if F:=glob.glob(I+'/*.in'):os.makedirs(O,511,1)
for y in F or[0]*(I=='/input'):
 a=open(y).read().split()[1:];h=open(O+y[len(I):-3]+'.out','w')if F else None
 while a:
  R,W=map(int,a[:2]);W+=1;g='#'*W+'#'.join(a[2:2+R])+'#'*W;a=a[2+R:];s,e=map(g.find,'SE');f=v={s};k=0
  while f and e not in f:f={p+x for p in f for x in(1,-1,W,-W)if g[p+x]>'#'}-v;v|=f;k+=1
  print(f and k or-1,file=h)