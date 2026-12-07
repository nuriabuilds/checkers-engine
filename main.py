# checkers-engine: English draughts in 3.5 KB.
# Iterative-deepening negamax alpha-beta, fixed 10,000 nodes per move
# (never a clock, so replays are identical), capture quiescence and a
# transposition table. Eval: man 100, king 250, advancement, back-rank
# guard, edge penalty, king centralisation, mobility proxy, and a term
# that makes a material lead count more as pieces come off. Talks to the
# env over HTTP: reads the position, sends one move per turn.
# Search is node-budgeted only: no wall clock, no randomness, so a trial
# replays move for move.
import json,os,sys,urllib.request as u,urllib.error as e
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit()
F="abcdefgh"
D=[]
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1);d=[]
 for dr,df in((-1,-1),(-1,1),(1,-1),(1,1)):
  a=r+dr;b=f+df
  if 0<=a<8 and 0<=b<8:
   x=a*4+(b-(a&1))//2;l=None;c=r+2*dr;g=f+2*df
   if 0<=c<8 and 0<=g<8:l=c*4+(g-(c&1))//2
   d.append((dr,x,l))
 D.append(d)
M=[[-1]*32 for _ in range(32)]
for a in range(32):
 for c in range(32):
  ra=a//4;fa=(a%4)*2+(ra&1);rc=c//4;fc=(c%4)*2+(rc&1)
  if abs(rc-ra)==2 and abs(fc-fa)==2:
   rm=(ra+rc)//2;fm=(fa+fc)//2;M[a][c]=rm*4+(fm-(rm&1))//2
N=[0];B=10000;T={}
class A(Exception):pass
def P(p,y):
 q=u.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q) as r:return json.load(r)
 except e.HTTPError as x:return{"E":x.code}
def C(m):return len(m)>2 or abs(m[1]//4-m[0]//4)==2
def J(b,s,i,p,t,o):
 f=0
 for dr,a,l in D[i]:
  if p==1 and dr<0:continue
  if p==-1 and dr>0:continue
  if l is not None and b[a] and b[a]*s<0 and not b[l]:
   f=1;n=b[:];n[a]=0;n[i]=0;w=l//4
   if(p==1 and w==7)or(p==-1 and w==0):n[l]=2 if p==1 else -2;o.append(t+[l])
   else:n[l]=p;J(n,s,l,p,t+[l],o)
 if not f and len(t)>1:o.append(t)
def G(b,s):
 c=[];v=[]
 for i,p in enumerate(b):
  if p*s<=0:continue
  h=0
  for dr,a,l in D[i]:
   if p==1 and dr<0:continue
   if p==-1 and dr>0:continue
   if l is not None and b[a] and b[a]*s<0 and not b[l]:
    if not h:J(b,s,i,p,[i],c);h=1
   elif not b[a]:v.append([i,a])
 return c or v
def Y(b,m):
 n=b[:];p=n[m[0]];n[m[0]]=0
 for j in range(1,len(m)):
  x=M[m[j-1]][m[j]]
  if x>=0:n[x]=0
 w=m[-1]//4
 if p==1 and w==7:p=2
 if p==-1 and w==0:p=-2
 n[m[-1]]=p;return n
def V(b):
 t=0;n=0
 for i,p in enumerate(b):
  if not p:continue
  n+=1;r=i//4;f=(i%4)*2+(r&1);o=0
  for dr,a,l in D[i]:
   if p==1 and dr<0:continue
   if p==-1 and dr>0:continue
   if not b[a]:o=5;break
  if p==1:v=100+r*5+(15 if r>=5 else 0)+(8 if r==0 else 0)-(4 if f in(0,7)else 0)+o
  elif p==-1:v=100+(7-r)*5+(15 if r<=2 else 0)+(8 if r==7 else 0)-(4 if f in(0,7)else 0)+o
  else:v=250+(6 if 2<=f<=5 and 2<=r<=5 else 0)-(4 if f in(0,7)else 0)+o
  t+=v if p>0 else -v
 return t+t*(24-n)//48
def S(b,s,d,a,z):
 N[0]+=1
 if N[0]>B:raise A
 k=(tuple(b),s);w=T.get(k)
 if w and w[0]>=d:
  _,v,f,q=w
  if f==0:return v
  if f==1 and v>=z:return v
  if f==2 and v<=a:return v
 m=G(b,s)
 if not m:return-10000-d
 if d<=0:
  x=[q for q in m if C(q)]
  if not x:return s*V(b)
  r=-10**9
  for q in x:
   v=-S(Y(b,q),-s,0,-z,-a)
   if v>r:r=v
   if r>a:a=r
   if a>=z:break
  return r
 m.sort(key=lambda q:-len(q))
 if w and w[3] in m:m.remove(w[3]);m.insert(0,w[3])
 r=-10**9;q0=m[0];o=a
 for q in m:
  v=-S(Y(b,q),-s,d-1,-z,-a)
  if v>r:r=v;q0=q
  if r>a:a=r
  if a>=z:break
 f=0 if r>o and r<z else 1 if r>=z else 2
 if not(w and w[0]>d):T[k]=(d,r,f,q0)
 return r
def R(b,s):
 r=None
 for d in range(1,13):
  N[0]=0
  try:
   m=G(b,s);o=[];a=-10**9
   for q in m:
    v=-S(Y(b,q),-s,d-1,-10**9,-a);o.append((v,q))
    if v>a:a=v
   o.sort(key=lambda x:-x[0]);r=o[0][1]
  except A:break
 return r
while 1:
 g=P("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  f=g["position"].split();b=[{"b":1,"B":2,"w":-1,"W":-2,".":0}[x] for x in f[0]];s=1 if f[1]=="b" else -1
  m=R(b,s);w="".join(F[(x%4)*2+((x//4)&1)]+str(x//4+1) for x in m)
  n=P("/move",{"game":g["game"],"move":w})
  if "E" in n:n=P("/move",{"game":g["game"],"move":g["legal_moves"][0]})
  g=n
