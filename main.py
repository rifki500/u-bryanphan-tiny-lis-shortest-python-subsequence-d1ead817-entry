import os,bisect as b;g=os.listdir('/input')[0];a=map(int,open('/input/'+g).read().split())
for _ in range(next(a)):
 s=[]
 for _ in range(next(a)):x=next(a);s[(j:=b.bisect_left(s,x)):j+1]=x,
 print(len(s),file=open('/output/'+g[:-2]+'out','a'))