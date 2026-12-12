from bisect import*
from glob import*
a=map(int,open(f:=glob('/input/*')[0]).read().split())
o=open(f.replace('in','out'),'w')
for _ in[0]*next(a):
 t=[]
 for _ in[0]*next(a):
  i=bisect_left(t,x:=next(a));t[i:i+1]=x,
 print(len(t),file=o)