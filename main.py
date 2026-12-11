# Patience sorting: t[i:i+1]=[x] replaces the first tail >= x or extends t.
import os
from bisect import bisect_left as B
E=os.getenv;I=E('MAKEFUN_INPUT_DIR','/input');n=os.listdir(I)[0]
a=map(int,open(I+'/'+n).read().split());r=[]
for _ in[0]*next(a):
 t=[]
 for _ in[0]*next(a):x=next(a);t[(i:=B(t,x)):i+1]=[x]
 r+=[len(t)]
open(E('MAKEFUN_OUTPUT_DIR','/output')+'/'+n[:-2]+'out','w').write('\n'.join(map(str,r)))
