from glob import*
a=glob('/input/*')[0];L=open(a).read().split('\n');i=1;o=''
for _ in[0]*int(L[0]):
 r,c=map(int,L[i].split());g='#'.join(L[i+1:i+r+1]);i+=r+1;w=c+1;m=int(''.join('10'[x=='#']for x in g)[::-1],2);v=f=1<<g.index('S');e=1<<g.index('E');d=0
 while f&e==0<f:f=(f<<1|f>>1|f<<w|f>>w)&m&~v;v|=f;d+=1
 o+=f'{d if f&e else-1}\n'
open('/output/'+a[7:-2]+'out','w').write(o)
