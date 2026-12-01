import os,json,urllib.request as u
U=os.environ['MAKEFUN_ENV_URL']
def P(p,d):
 q=u.Request(U+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 return json.loads(u.urlopen(q).read())
A=[0,0,2,4,7,11,16,0]
F='abcdefgh'
def RF(s):
 return s>>2,(s&3)*2+(s>>2&1)
def NB(s,dr,df):
 r,f=RF(s)
 r+=dr
 f+=df
 return r*4+(f-(r&1))//2 if 0<=r<8 and 0<=f<8 else -1
D=((1,-1),(1,1),(-1,-1),(-1,1))
PM=[0]*32
PK=[0]*32
JT=[0]*32
for s in range(32):
 r,f=RF(s)
 PM[s]=A[r]+(3 if 2<=r<6 and 2<=f<6 else 0)-(f in(0,7))+(8 if r==0 and f in(2,6) else 4 if r==0 and f==4 else 0)
 PK[s]=3*(min(f,7-f)+min(r,7-r))-6
 j=[]
 for dr,df in D:
  m=NB(s,dr,df)
  if m>=0:j.append((dr,m,NB(m,dr,df)))
 JT[s]=tuple(j)
def JM(B,W,K,sd,s,pa,out):
 kg=K>>s&1
 fw=1 if sd==0 else -1
 E=W if sd==0 else B
 O=B|W
 fd=0
 for dr,m,t in JT[s]:
  if t<0:continue
  if not kg and dr!=fw:continue
  if not E>>m&1 or O>>t&1:continue
  fd=1
  nb,nw=B,W
  if sd==0:
   nb=nb&~(1<<s)|1<<t
   nw&=~(1<<m)
  else:
   nw=nw&~(1<<s)|1<<t
   nb&=~(1<<m)
  nk=K&~(1<<s)&~(1<<m)
  pr=not kg and ((sd==0 and t>27) or (sd==1 and t<4))
  if kg or pr:nk|=1<<t
  if pr:out.append((pa+[t],nb,nw,nk))
  else:JM(nb,nw,nk,sd,t,pa+[t],out)
 if not fd and len(pa)>1:
  out.append((pa,B,W,K))
def GC(B,W,K,sd):
 o=[]
 x=B if sd==0 else W
 while x:
  b=x&-x
  x^=b
  s=b.bit_length()-1
  JM(B,W,K,sd,s,[s],o)
 return o
def GQ(B,W,K,sd):
 o=[]
 x=B if sd==0 else W
 fw=1 if sd==0 else -1
 while x:
  b=x&-x
  x^=b
  s=b.bit_length()-1
  kg=K>>s&1
  for dr,t,_ in JT[s]:
   if not kg and dr!=fw:continue
   if (B|W)>>t&1:continue
   nb,nw=B,W
   if sd==0:
    nb=nb&~(1<<s)|1<<t
   else:
    nw=nw&~(1<<s)|1<<t
   nk=K&~(1<<s)
   if kg or (sd==0 and t>27) or (sd==1 and t<4):nk|=1<<t
   o.append(([s,t],nb,nw,nk))
 return o
def GN(B,W,K,sd):
 c=GC(B,W,K,sd)
 return c if c else GQ(B,W,K,sd)
def EV(B,W,K):
 d=0
 mt=0
 pc=0
 for M,S in ((B,0),(W,1)):
  x=M
  while x:
   b=x&-x
   x^=b
   s=b.bit_length()-1
   pc+=1
   if K&b:
    q=130
    v=130+PK[s]
   else:
    q=100
    v=100+PM[s if S==0 else 31-s]
   if S==0:
    d+=v
    mt+=q
   else:
    d-=v
    mt-=q
 return d+mt*(24-pc)//96
N=[0];LIM=20000;TT={};KL={};HI={}
class BO(Exception):pass
def SC(B,W,K,sd,dp,al,be,pl):
 N[0]+=1
 if N[0]>LIM:
  raise BO
 ky=(B,W,K,sd)
 e=TT.get(ky)
 bp=None
 if e and e[0]>=dp:
  bp=e[3]
  if e[2]==0:
   return e[1]
  if e[2]==1:
   al=max(al,e[1])
  else:
   be=min(be,e[1])
  if al>=be:
   return e[1]
 if dp<=0:
  v=EV(B,W,K)*(1 if sd==0 else -1)
  if v>=be:
   return v
  al=max(al,v)
  ms=GC(B,W,K,sd)
  if not ms:
   if GQ(B,W,K,sd):
    return v
   return -99999+pl
 else:
  ms=GN(B,W,K,sd)
  if not ms:
   return -99999+pl
 a0=al
 bv=-10**9
 for m in sorted(ms,key=lambda m:(m[0]==bp)*1000000+1000*(len(m[0])-1)+(m[0] in KL.get(pl,()))*5000+HI.get((m[0][0],m[0][-1]),0),reverse=True):
  v=-SC(m[1],m[2],m[3],1-sd,dp-1,-be,-al,pl+1)
  if v>bv:
   bv=v
   bp=m[0]
  al=max(al,v)
  if al>=be:
   if len(m[0])==2:
    KL[pl]=([m[0]]+KL.get(pl,[]))[:2]
    HI[(m[0][0],m[0][-1])]=HI.get((m[0][0],m[0][-1]),0)+dp*dp
   break
 TT[ky]=(dp,bv,0 if a0<bv<be else 1 if bv>=be else 2,bp)
 return bv
def BM(B,W,K,sd):
 ms=GN(B,W,K,sd)
 if not ms:
  return None
 if len(ms)==1:
  return ms[0]
 bs=ms[0]
 d=1
 while N[0]<LIM:
  try:
   bv=-10**9
   bb=bs
   al=-10**9
   for m in sorted(ms,key=lambda m:len(m[0]),reverse=True):
    v=-SC(m[1],m[2],m[3],1-sd,d-1,-10**9,-al,1)
    if v>bv:
     bv=v
     bb=m
    al=max(al,v)
   bs=bb
   d+=1
  except BO:
   break
 return bs
def NM(s):
 r,f=RF(s)
 return F[f]+str(r+1)
cg=-1
while 1:
 g=P('/game',{})
 if g.get('status')=='done':
  break
 st,sd,_=g['position'].split();sd=sd=='w'
 B=W=K=0
 for i,ch in enumerate(st):
  if ch!='.':
   t=1<<i
   if ch in 'bB':
    B|=t
   else:
    W|=t
   if ch.isupper():
    K|=t
 if g['game']!=cg:cg=g['game'];TT.clear();KL.clear();HI.clear()
 N[0]=0
 m=BM(B,W,K,sd)
 if m is None:
  P('/resign',{'game':g['game']})
 else:
  P('/move',{'game':g['game'],'move':''.join(NM(x) for x in m[0])})
