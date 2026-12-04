import json,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
S=[-1]*128;J=[-1]*128
for s in range(32):
 r=s//4;f=(s%4)*2+r%2
 for d in range(4):
  a=(1,1,-1,-1)[d];b=(-1,1,-1,1)[d];x=r+a;y=f+b
  if 0<=x<8 and 0<=y<8:S[s*4+d]=x*4+y//2
  x=r+2*a;y=f+2*b
  if 0<=x<8 and 0<=y<8:J[s*4+d]=x*4+y//2
MP=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
KP=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
M=100000;T={};H=[0]*1024;KL=[0]*64;ND=[0];LIM=20000;DR=((0,1),(2,3),(0,1,2,3))
A=Exception
def jp(sq,di,oc,th,tk,s0,cr,out):
 a=0
 for d in DR[di]:
  md=S[sq*4+d];ld=J[sq*4+d]
  if ld<0 or oc>>ld&1 or not th>>md&1:continue
  a=1;t=tk|1<<md
  if di<2 and (1<<ld)&cr:out.append((s0|ld<<5|1024,t))
  else:jp(ld,di,oc&~(1<<md),th&~(1<<md),t,s0,cr,out)
 if not a and tk:out.append((s0|sq<<5,tk))
def ev(B,W,K,sd):
 m=p=0
 for X,g in ((B,1),(W,-1)):
  x=X
  while x:
   b=x&-x;s=b.bit_length()-1;x^=b;t=s if g>0 else 31-s
   if K>>s&1:m+=g*130;p+=g*KP[t]
   else:m+=g*100;p+=g*MP[t]
 n=(B|W).bit_count();v=m+p+m*(24-n)//96
 return v if not sd else -v
def gen(B,W,K,sd):
 us=(B,W)[sd];th=(W,B)[sd];oc=B|W;cr=15<<28 if sd==0 else 15;out=[]
 while us:
  b=us&-us;sq=b.bit_length()-1;us^=b;jp(sq,2 if K>>sq&1 else sd,oc&~b,th,0,sq,cr,out)
 if out:return out
 us=(B,W)[sd]
 while us:
  b=us&-us;sq=b.bit_length()-1;us^=b;di=2 if K>>sq&1 else sd
  for d in DR[di]:
   t=S[sq*4+d]
   if t>=0 and not oc>>t&1:out.append((sq|t<<5|(1024 if di<2 and (1<<t)&cr else 0),0))
 return out
def mk(B,W,K,sd,pc,c):
 f=pc&31;t=pc>>5&31;cr=pc>>10&1
 if not sd:B=B^(1<<f)|(1<<t);W&=~c
 else:W=W^(1<<f)|(1<<t);B&=~c
 K2=K&~c
 if K>>f&1:K2^=(1<<f)|(1<<t)
 elif cr:K2|=1<<t
 return B,W,K2
def sr(B,W,K,sd,d,a,b,pl,q,gp):
 ND[0]+=1
 if ND[0]>LIM:raise A
 if q>=40 or gp>=400:return 0
 ms=gen(B,W,K,sd)
 if not ms:return -M+pl
 if d<=0 and not ms[0][1]:return ev(B,W,K,sd)
 if d<0:d=0
 k=B|W<<32|K<<64|sd<<96|q<<97;e=T.get(k);tm=-1
 if e and e[0]>=d:
  s=e[1]
  if s>90000:s-=pl
  elif s<-90000:s+=pl
  if e[2]==1 or e[2]==2 and s>=b or e[2]==3 and s<=a:return s
  tm=e[3]
 o=[]
 for pc,c in ms:
  if pc==tm:v=1000000
  elif c:v=100000+(c.bit_count()*4+(c&K).bit_count())*1000+(100 if pc>>10&1 else 0)
  elif pc>>10&1:v=50000
  elif pc==KL[pl]:v=20000
  else:v=H[pc&1023]
  o.append((-v,pc,c))
 o.sort();a0=a;best=-M-1;bm=o[0][1:];fv=1
 for _,pc,c in o:
  B2,W2,K2=mk(B,W,K,sd,pc,c)
  if fv:s=-sr(B2,W2,K2,1-sd,d-1,-b,-a,pl+1,0 if c else q+1,gp+1);fv=0
  else:
   s=-sr(B2,W2,K2,1-sd,d-1,-a-1,-a,pl+1,0 if c else q+1,gp+1)
   if a<s<b:s=-sr(B2,W2,K2,1-sd,d-1,-b,-a,pl+1,0 if c else q+1,gp+1)
  if s>best:best=s;bm=(pc,c)
  if s>a:a=s
  if a>=b:
   if not c and not pc>>10&1:
    KL[pl]=pc
    H[pc&1023]+=d*d+1
   break
 s=best+pl if best>90000 else best-pl if best<-90000 else best
 T[k]=(d,s,3 if best<=a0 else 2 if best>=b else 1,bm[0])
 return best
def best(B,W,K,sd,q,gp):
 ms=list(dict.fromkeys(gen(B,W,K,sd)))
 if len(ms)==1:return ms[0]
 ordr=ms;bm=ms[0];ND[0]=0
 for d in range(1,13):
  lb=bm;al=-M-1;sc={}
  try:
   for pc,c in ordr:
    B2,W2,K2=mk(B,W,K,sd,pc,c)
    s=-sr(B2,W2,K2,1-sd,d-1,-M-1,-al,1,0 if c else q+1,gp+1)
    sc[(pc,c)]=s
    if s>al:al=s;lb=(pc,c)
   ordr.sort(key=lambda m:sc.get(m,0),reverse=True);bm=lb
   if al>=M-100:break
  except A:break
 return bm
def mvof(L,pc,c):
 for mv in L:
  a=[(ord(mv[i])-97,int(mv[i+1])-1) for i in range(0,len(mv),2)];cp=0
  for x,y in zip(a,a[1:]):
   if abs(x[1]-y[1])==2:cp|=1<<((x[1]+y[1])//2*4+(x[0]+y[0])//4)
  if a[0][1]*4+a[0][0]//2==pc&31 and a[-1][1]*4+a[-1][0]//2==pc>>5&31 and cp==c:return mv
def post(p,b):
 try:return json.load(u.urlopen(U+p,json.dumps(b).encode()))
 except Exception as e:raise SystemExit(e)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  z=g["position"].split();B=W=K=0
  for i,ch in enumerate(z[0]):
   if ch in "bB":B|=1<<i
   elif ch in "wW":W|=1<<i
   if ch in "BW":K|=1<<i
  sd=z[1]!="b";pc,c=best(B,W,K,sd,int(z[2]),g["plies"])
  g=post("/move",{"game":g["game"],"move":mvof(g["legal_moves"],pc,c)})
