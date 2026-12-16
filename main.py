import os
g=os.getenv
i=g('MAKEFUN_INPUT_DIR','/input');o=g('MAKEFUN_OUTPUT_DIR','/output');n=os.listdir(i)[0]
t=open(i+'/'+n).read().split();p=1;a=''
while t[p:]:
 R,C=map(int,t[p:p+2]);p+=2
 s='#'*-~C+'#'.join(t[p:p+R])+'#'*-~C;p+=R
 f={s.index('S')};v=f;k=0;e=s.index('E')
 while f and e not in f:
  f={x+d for x in f for d in(-1,1,~C,-~C)if s[x+d]!='#'}-v;v|=f;k+=1
 a+=f"{k*(e in f)or-1}\n"
open(o+'/'+n[:-3]+'.out','w').write(a)