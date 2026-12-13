from glob import*
t=open(p:=glob('/input/*')[0]).read().split()[1:]
w=open(f'/output/{p[7:-2]}out','w')
while t:
 R,C=map(int,t[:2]);g='#'.join(t[2:R+2])+'#'*-~C;t=t[R+2:];f=v={g.find('S')};e=g.find('E');d=0
 while f and e not in f:f={x+z for x in f for z in(1,-1,-~C,~C)if'#'<g[x+z]}-v;v|=f;d+=1
 print([-1,d][e in f],file=w)