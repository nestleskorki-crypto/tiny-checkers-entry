import json,os,urllib.request
U=os.environ["MAKEFUN_ENV_URL"]
def post(p,b):
 try:return json.load(urllib.request.urlopen(urllib.request.Request(U+p,data=json.dumps(b).encode())))
 except:return{"status":"error"}
RC=[(i//4,2*(i%4)+i//4%2)for i in range(32)]
M=(1<<32)-1;E=252645135;O=M^E;F0=16843009;F7=2155905152
SF=(lambda x:((x&E&~F0)<<3|(x&O)<<4)&M,lambda x:((x&E)<<4|(x&O&~F7)<<5)&M,lambda x:((x&O)>>4|(x&E&~F0)>>5),lambda x:((x&O&~F7)>>3|(x&E)>>4))
EV=[[0]*32,[0]*32]
for i in range(32):
 r,f=RC[i]
 EV[0][i]=100+(5,4,6,10,16,24,36,0)[r]+3*(f in(3,4))-2*(f in(0,7))
 EV[1][i]=210+2*min(r,7-r)+(0,3,5,5,5,5,3,0)[f]
def ev(b,w,k):
 t=0
 for x,g in((b,1),(w,-1)):
  while x:
   l=x&-x;i=l.bit_length()-1;t+=g*EV[(k>>i)&1][i if g>0 else 31-i];x^=l
 return t
def caps(b,w,k,bt,i,kg,s,path,res):
 en=w if s>0 else b;occ=b|w;ex=0
 for f in SF if kg else SF[:2]if s>0 else SF[2:]:
  m=f(bt)
  if m&en:
   l=f(m)
   if l and not l&occ:
    ex=1;j=l.bit_length()-1;nb,nw,nk=b,w,k
    if s>0:nw^=m;nb=nb^bt|l
    else:nb^=m;nw=nw^bt|l
    nk=nk&~m&~bt|(l if kg else 0)
    if not kg and RC[j][0]in(0,7):res.append(tuple(path+[j]))
    else:caps(nb,nw,nk,l,j,kg,s,path+[j],res)
 if not ex and len(path)>1:res.append(tuple(path))
def gen(b,w,k,s):
 own=b if s>0 else w;en=w if s>0 else b;occ=b|w;res=[]
 fd=SF[:2]if s>0 else SF[2:];bd=SF[2:]if s>0 else SF[:2]
 cap=any(f(f(own)&en)&~occ for f in fd)
 if not cap and own&k:cap=any(f(f(own&k)&en)&~occ for f in bd)
 x=own
 if cap:
  while x:
   l=x&-x;i=l.bit_length()-1;caps(b,w,k,l,i,(k>>i)&1,s,[i],res);x^=l
  return res
 while x:
  l=x&-x;i=l.bit_length()-1;kg=(k>>i)&1
  for f in SF if kg else SF[:2]if s>0 else SF[2:]:
   t=f(l)&~occ
   if t:res.append((i,t.bit_length()-1))
  x^=l
 return res
def do(b,w,k,mv):
 i=mv[0];bt=1<<i;kg=(k>>i)&1;bl=(b>>i)&1
 if bl:b^=bt
 else:w^=bt
 k&=~bt
 for a,c in zip(mv,mv[1:]):
  if abs(RC[c][0]-RC[a][0])==2:
   mb=1<<((a+c+(a//4&1))//2);b&=~mb;w&=~mb;k&=~mb
 j=mv[-1]
 if bl:b|=1<<j
 else:w|=1<<j
 if kg or RC[j][0]in(0,7):k|=1<<j
 return b,w,k
def iscap(mv):return abs(RC[mv[1]][0]-RC[mv[0]][0])==2
TT={};ND=0;BUD=12500;KL=[[0,0]for _ in range(128)]
class TO(Exception):pass
def srch(b,w,k,s,d,a,be,nc,pl,ply):
 global ND;ND+=1
 if ND>BUD:raise TO
 if nc>=40 or pl<=0:return 0
 mv=gen(b,w,k,s)
 if not mv:return-100000+ply
 cp=iscap(mv[0])
 if d<=0 and not cp:return s*ev(b,w,k)
 h=(b,w,k,s);e=TT.get(h)if d>0 else None
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:a=max(a,e[1])
  else:be=min(be,e[1])
  if a>=be:return e[1]
 kl=KL[ply]
 mv.sort(key=lambda m:(0,-len(m))if cp else(1,0)if m in kl else(2,0))
 if e and e[3]in mv:mv.remove(e[3]);mv.insert(0,e[3])
 v=-200000;bm=mv[0];a0=a;fst=1;idx=0
 for m in mv:
  nb,nw,nk=do(b,w,k,m);cn=0 if cp else nc+1;idx+=1
  if fst:q=-srch(nb,nw,nk,-s,d-1,-be,-a,cn,pl-1,ply+1);fst=0
  else:
   r=1 if idx>3 and d>=3 and not cp else 0
   q=-srch(nb,nw,nk,-s,d-1-r,-a-1,-a,cn,pl-1,ply+1)
   if r and q>a:q=-srch(nb,nw,nk,-s,d-1,-a-1,-a,cn,pl-1,ply+1)
   if a<q<be:q=-srch(nb,nw,nk,-s,d-1,-be,-a,cn,pl-1,ply+1)
  if q>v:v=q;bm=m
  a=max(a,v)
  if a>=be:
   if not cp and kl[0]!=m:kl[1]=kl[0];kl[0]=m
   break
 if d>0:TT[h]=(d,v,0 if a0<v<be else 2 if v<=a0 else 1,bm)
 return v
def best(b,w,k,s,nc,pl):
 global ND
 if len(TT)>500000:TT.clear()
 for r in KL:r[0]=r[1]=0
 mv=gen(b,w,k,s)
 if len(mv)==1:return mv[0]
 ND=0;bm=mv[0]
 for d in range(1,40):
  try:srch(b,w,k,s,d,-200000,200000,nc,pl,0)
  except TO:break
  e=TT.get((b,w,k,s))
  if e:bm=e[3]
  if ND>BUD:break
 return bm
while True:
 g=post("/game",{})
 if g.get("status")=="done":break
 TT.clear()
 while g.get("status")=="your_move":
  P=g["position"].split();b=w=k=0
  for i,c in enumerate(P[0]):
   if c!=".":
    if c in"bB":b|=1<<i
    else:w|=1<<i
    if c in"BW":k|=1<<i
  s=1 if g["colour"]=="black"else-1
  mv=best(b,w,k,s,int(P[2]),g["max_plies"]-g["plies"])
  r=post("/move",{"game":g["game"],"move":"".join("abcdefgh"[RC[i][1]]+str(RC[i][0]+1)for i in mv)})
  if r.get("status")=="error":
   r=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
  g=r
