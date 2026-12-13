from bisect import*;from glob import*;f,=glob('/input/*')
for l in [*open(f)][2::2]:
 d=[]
 for x in map(int,l.split()):i=bisect(d,x-1);d[i:i+1]=[x]
 print(len(d),file=open(f'/output/{f[7:-2]}out','a'))