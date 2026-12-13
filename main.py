from bisect import*
import os
i=os.getenv('MAKEFUN_INPUT_DIR','/input');o=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(i)[0]
a=[*map(int,open(i+'/'+f).read().split())]
w=open(o+'/'+f[:-2]+'out','w').write
p=1
while a[p:]:
 n=a[p];p+=n+1;t=[]
 for x in a[p-n:p]:t[(j:=bisect_left(t,x)):j+1]=x,
 w(f'{len(t)}\n')
