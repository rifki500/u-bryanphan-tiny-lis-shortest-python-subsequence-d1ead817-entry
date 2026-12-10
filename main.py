import os,bisect as b;f=os.listdir('/input')[0];a=map(int,open('/input/'+f).read().split())
for _ in range(next(a)):
 s=[]
 for _ in range(next(a)):x=next(a);s[(j:=b.bisect_left(s,x)):j+1]=x,
 print(len(s),file=open('/output/'+f[:-2]+'out','a'))