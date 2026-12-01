import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
def post(p,b):
 r=u.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as x:return json.load(x)
 except Exception as e:sys.exit(f"{p}: {e}")
F="abcdefgh";D=((1,-1),(1,1),(-1,-1),(-1,1))
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
for s in range(32):
 r,f=s>>2,(s&3)*2+(s>>2&1)
 for d,(a,b) in enumerate(D):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:S[s][d]=x*4+(y>>1)
  x,y=r+2*a,f+2*b
  if 0<=x<8 and 0<=y<8:J[s][d]=x*4+(y>>1)
A=[0,0,2,4,7,11,16,0];MN=[0]*32;KN=[0]*32
for s in range(32):
 r,f=s>>2,(s&3)*2+(s>>2&1)
 m=A[r]
 if 2<=r<=5 and 2<=f<=5:m+=3
 if f==0 or f==7:m-=1
 if r==0:m+=8 if f in(2,6) else 4 if f==4 else 0
 MN[s]=m;c=min(f,7-f)+min(r,7-r);KN[s]=3*c-6
MT=100000;N=[0];TT={};KL={};LIM=20000
def ev(B,W,K,sd):
 a=0;p=0;b=B
 while b:
  l=b&-b;s=l.bit_length()-1;b^=l
  if (K>>s)&1:a+=130;p+=KN[s]
  else:a+=100;p+=MN[s]
 w=W
 while w:
  l=w&-w;s=l.bit_length()-1;w^=l
  if (K>>s)&1:a-=130;p-=KN[31-s]
  else:a-=100;p-=MN[31-s]
 n=B.bit_count()+W.bit_count();s=a+p+a*(24-n)//96
 return s if sd==0 else -s
def jm(st,sq,kg,ds,oc,en,pa,cp,out,sd):
 f=False
 for d in ds:
  la=J[sq][d]
  if la<0 or (oc>>la)&1:continue
  md=S[sq][d]
  if not (en>>md)&1:continue
  f=True;nm=1<<md;cr=(not kg) and ((la>=28) if sd==0 else (la<4))
  if cr:out.append((pa+(la,),cp|nm))
  else:jm(st,la,kg,ds,oc&~nm,en&~nm,pa+(la,),cp|nm,out,sd)
 if not f and cp:out.append((pa,cp))
def gn(B,W,K,sd):
 us=B if sd==0 else W;en=W if sd==0 else B;oc=B|W;out=[];m=us
 while m:
  l=m&-m;s=l.bit_length()-1;m^=l;k=(K>>s)&1
  ds=(0,1,2,3) if k else ((0,1) if sd==0 else (2,3))
  jm(s,s,k,ds,oc&~(1<<s),en,(s,),0,out,sd)
 if out:return out
 m=us
 while m:
  l=m&-m;s=l.bit_length()-1;m^=l;k=(K>>s)&1
  ds=(0,1,2,3) if k else ((0,1) if sd==0 else (2,3))
  for d in ds:
   t=S[s][d]
   if t>=0 and not (oc>>t)&1:out.append(((s,t),0))
 return out
def ap(B,W,K,sd,mv):
 p,c=mv;f=p[0];t=p[-1];wk=(K>>f)&1
 if sd==0:
  B&=~(1<<f);W&=~c;cr=(not wk) and t>=28;B|=1<<t
 else:
  W&=~(1<<f);B&=~c;cr=(not wk) and t<4;W|=1<<t
 K=K&~(1<<f)|(1<<t) if wk or cr else K&~(1<<f)
 return B,W,K
def sc(B,W,K,sd,dep,al,be,ply):
 N[0]+=1
 if N[0]>LIM:raise TimeoutError
 k=(B,W,K,sd);e=TT.get(k)
 if e and e[0]>=dep:
  _,s,fl,_,_=e
  if fl==0:return s
  if fl==1 and s>=be:return s
  if fl==2 and s<=al:return s
 mv=gn(B,W,K,sd)
 if not mv:return -MT+ply
 if dep<=0:
  mv=[x for x in mv if x[1]]
  if not mv:return ev(B,W,K,sd)
 bt=None
 if e:bt=(e[3],e[4])
 def o(x):
  if bt and x[0][0]==bt[0] and x[0][-1]==bt[1]:return -99999
  if KL.get(ply)==(x[0][0],x[0][-1]):return -99998
  v=0;c=x[1]
  while c:
   l=c&-c;s=l.bit_length()-1;c^=l;v+=130 if (K>>s)&1 else 100
  return -v
 mv.sort(key=o);bs=-MT;a=al
 for x in mv:
  B2,W2,K2=ap(B,W,K,sd,x)
  s=-sc(B2,W2,K2,sd^1,dep-1,-be,-a,ply+1)
  if s>bs:bs=s;bt=(x[0][0],x[0][-1])
  if bs>a:a=bs
  if a>=be:KL[ply]=(x[0][0],x[0][-1]);break
 fl=2 if bs<=al else 1 if bs>=be else 0
 TT[k]=(dep,bs,fl,bt[0],bt[1])
 return bs
def bm(B,W,K,sd):
 mv=gn(B,W,K,sd)
 if len(mv)==1:return mv[0]
 N[0]=0;best=mv[0];d=1
 while d<40:
  try:
   bs=-MT;bb=None
   for x in mv:
    B2,W2,K2=ap(B,W,K,sd,x)
    s=-sc(B2,W2,K2,sd^1,d-1,-MT,MT,1)
    if s>bs:bs=s;bb=x
   best=bb;d+=1
  except TimeoutError:break
 return best
def ps(po):
 t=po.split();B=0;W=0;K=0
 for i,ch in enumerate(t[0]):
  if ch=='b':B|=1<<i
  elif ch=='B':B|=1<<i;K|=1<<i
  elif ch=='w':W|=1<<i
  elif ch=='W':W|=1<<i;K|=1<<i
 return B,W,K,0 if t[1]=='b' else 1
def nm(sq):
 r,f=sq>>2,(sq&3)*2+(sq>>2&1)
 return F[f]+str(r+1)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  B,W,K,sd=ps(g["position"])
  mv=bm(B,W,K,sd)
  g=post("/move",{"game":g["game"],"move":"".join(nm(s) for s in mv[0])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
