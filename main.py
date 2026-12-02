import json,os,urllib.request
U=os.environ["MAKEFUN_ENV_URL"]
def post(p,b):
 try:return json.load(urllib.request.urlopen(urllib.request.Request(U+p,data=json.dumps(b).encode())))
 except Exception:return{"status":"error"}
RC=[(i>>2,((i&3)<<1)|((i>>2)&1))for i in range(32)]
IX={((r&1)+2*k,r):r*4+k for r in range(8)for k in range(4)}
NB=[];JP=[]
for i in range(32):
 r,f=RC[i];n=[];j=[]
 for df,dr in((1,1),(-1,1),(1,-1),(-1,-1)):
  a=IX.get((f+df,r+dr),-1);n.append(a);j.append((a,IX.get((f+2*df,r+2*dr),-1)))
 NB.append(n);JP.append(j)
def pst(i,k):
 r,f=RC[i]
 if k==1:return(0,4,6,10,16,24,36,0)[r]+5*(r==0)+3*(f in(3,4))-2*(f in(0,7))
 return 2*min(r,7-r)+(0,3,5,5,5,5,3,0)[f]
EV=[[0]*32,[0]*32]
for i in range(32):
 EV[0][i]=100+pst(i,1);EV[1][i]=210+pst(i,2)
def ev(b):
 s=0
 for i,p in enumerate(b):
  if p>0:s+=EV[p-1][i]
  elif p<0:s-=EV[-p-1][31-i]
 return s
def dirs(p):
 return(0,1)if p==1 else(2,3)if p==-1 else(0,1,2,3)
def caps(b,i,p,path,res):
 ex=0
 for d in dirs(p):
  m,l=JP[i][d]
  if l>=0 and not b[l] and b[m]*p<0:
   c=b[m];b[m]=0;b[i]=0;b[l]=p;ex=1
   if abs(p)==1 and RC[l][0]in(0,7):res.append(tuple(path+[l]))
   else:caps(b,l,p,path+[l],res)
   b[m]=c;b[i]=p;b[l]=0
 if not ex and len(path)>1:res.append(tuple(path))
def gen(b,s):
 res=[]
 for i in range(32):
  if b[i]*s>0:caps(b,i,b[i],[i],res)
 if res:return res
 for i in range(32):
  p=b[i]
  if p*s>0:
   for d in dirs(p):
    j=NB[i][d]
    if j>=0 and not b[j]:res.append((i,j))
 return res
def do(b,mv):
 b=b[:];p=b[mv[0]];b[mv[0]]=0
 for a,c in zip(mv,mv[1:]):
  if abs(RC[c][0]-RC[a][0])==2:
   b[IX[((RC[a][1]+RC[c][1])//2,(RC[a][0]+RC[c][0])//2)]]=0
 if abs(p)==1 and RC[mv[-1]][0]in(0,7):p*=2
 b[mv[-1]]=p;return b
def iscap(mv):return abs(RC[mv[1]][0]-RC[mv[0]][0])==2
Z=[];x=987654321
for i in range(161):
 x=(x*1103515245+12345)&0x7fffffff;Z.append(x)
def hsh(b,s):
 h=0
 for i,p in enumerate(b):
  if p:h^=Z[i*5+p+2]
 return h^(Z[160]if s<0 else 0)
TT={};ND=0;BUD=20000
class TO(Exception):pass
def qs(b,s,a,be,nc,pl):
 global ND;ND+=1
 if ND>BUD:raise TO
 if nc>=40 or pl<=0:return 0
 mv=gen(b,s)
 if not mv:return-100000
 if not iscap(mv[0]):return s*ev(b)
 v=-200000
 for m in mv:
  v=max(v,-qs(do(b,m),-s,-be,-a,0,pl-1))
  a=max(a,v)
  if a>=be:break
 return v
def srch(b,s,d,a,be,nc,pl,ply):
 global ND;ND+=1
 if ND>BUD:raise TO
 if len(TT)>400000:TT.clear()
 if nc>=40 or pl<=0:return 0
 mv=gen(b,s)
 if not mv:return-100000+ply
 if d<=0:return qs(b,s,a,be,nc,pl)
 h=hsh(b,s);e=TT.get(h)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:a=max(a,e[1])
  else:be=min(be,e[1])
  if a>=be:return e[1]
 mv.sort(key=lambda m:(0,-len(m))if iscap(m)else(1,0))
 if e and e[3]in mv:mv.remove(e[3]);mv.insert(0,e[3])
 v=-200000;bm=mv[0];a0=a;fst=1
 for m in mv:
  cb=do(b,m);cn=0 if iscap(m)else nc+1
  if fst:w=-srch(cb,-s,d-1,-be,-a,cn,pl-1,ply+1);fst=0
  else:
   w=-srch(cb,-s,d-1,-a-1,-a,cn,pl-1,ply+1)
   if a<w<be:w=-srch(cb,-s,d-1,-be,-a,cn,pl-1,ply+1)
  if w>v:v=w;bm=m
  a=max(a,v)
  if a>=be:break
 TT[h]=(d,v,0 if a0<v<be else 2 if v<=a0 else 1,bm)
 return v
def best(b,s,nc,pl):
 global ND
 mv=gen(b,s)
 if len(mv)==1:return mv[0]
 ND=0;bm=mv[0]
 for d in range(1,40):
  try:
   v=-200000;a=-200000;lm=bm
   for m in mv:
    w=-srch(do(b,m),-s,d-1,-200000,-a,0 if iscap(m)else nc+1,pl-1,1)
    if w>v:v=w;lm=m
    a=max(a,v)
   bm=lm
  except TO:break
  if ND>BUD:break
 return bm
def name(mv):
 return"".join("abcdefgh"[RC[i][1]]+str(RC[i][0]+1)for i in mv)
MP={"b":1,"B":2,"w":-1,"W":-2,".":0}
while True:
 g=post("/game",{})
 if g.get("status")=="done":break
 TT.clear()
 while g.get("status")=="your_move":
  pos=g["position"].split();b=[MP[c]for c in pos[0]]
  s=1 if g["colour"]=="black"else-1
  mv=best(b,s,int(pos[2]),g["max_plies"]-g["plies"])
  r=post("/move",{"game":g["game"],"move":name(mv)})
  if r.get("status")=="error":
   r=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
  g=r
 print("game",g.get("game"),g.get("outcome"),g.get("reason"))
print("done",g.get("wins"),g.get("draws"),g.get("losses"))
