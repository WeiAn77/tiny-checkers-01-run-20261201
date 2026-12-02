import os,json,urllib.request as u
U=os.environ['MAKEFUN_ENV_URL']
D=((1,-1),(1,1),(-1,-1),(-1,1))
BUD=12000
N=0
TT={}
MP={'b':1,'B':2,'w':-1,'W':-2,'.':0}
class A(Exception):pass
def nb(i,dr,df):
 r=i>>2;f=(i&3)*2+(r&1);x=r+dr;y=f+df
 return x*4+((y-(x&1))>>1) if 0<=x<8 and 0<=y<8 else -1
def J(B,i,p,s,P):
 o=[]
 for dr,df in D:
  if p*p<4 and dr!=s:continue
  m=nb(i,dr,df)
  if m>=0 and B[m]*s<0:
   l=nb(m,dr,df)
   if l>=0 and not B[l]:
    q=B[m];B[m]=0;B[i]=0
    k=p;cr=p*p<4 and l>>2==(7 if s>0 else 0)
    if cr:k=2*s
    B[l]=k
    z=[] if cr else J(B,l,k,s,P+[l])
    o+=z or [tuple(P+[l])]
    B[l]=0;B[m]=q;B[i]=p
 return o
def G(B,s):
 c=[]
 for i,p in enumerate(B):
  if p*s>0:c+=J(B,i,p,s,[i])
 if c:return c
 m=[]
 for i,p in enumerate(B):
  if p*s>0:
   for dr,df in D:
    if p*p<4 and dr!=s:continue
    j=nb(i,dr,df)
    if j>=0 and not B[j]:m.append((i,j))
 return m
def E(B):
 t=0
 for i,p in enumerate(B):
  if p:
   r=i>>2;f=(i&3)*2+(r&1);c=min(f,7-f)
   if p==1:t+=100+7*r+2*c
   elif p==2:t+=170+2*(c+min(r,7-r))
   elif p==-1:t-=100+7*(7-r)+2*c
   else:t-=170+2*(c+min(r,7-r))
 return t
def ap(B,x):
 p=B[x[0]];B[x[0]]=0;z=[]
 for a,b in zip(x,x[1:]):
  if abs((b>>2)-(a>>2))==2:
   m=(a+b)//2+((a>>2)&1);z.append((m,B[m]));B[m]=0
 B[x[-1]]=p
 if p==1 and x[-1]>>2==7:B[x[-1]]=2
 if p==-1 and x[-1]>>2==0:B[x[-1]]=-2
 return (x[0],x[-1],p,z)
def un(B,w):
 a,b,p,z=w;B[a]=p;B[b]=0
 for m,q in z:B[m]=q
def Q(B,s,a,b):
 global N;N+=1
 if N>BUD:raise A
 m=G(B,s)
 if not m:return -10000
 if abs((m[0][1]>>2)-(m[0][0]>>2))==2:
  for x in m:
   w=ap(B,x)
   try:v=-Q(B,-s,-b,-a)
   finally:un(B,w)
   if v>=b:return b
   if v>a:a=v
  return a
 v=E(B)*s
 if v>=b:return b
 return a if a>v else v
def S(B,s,d,a,b,pl):
 global N;N+=1
 if N>BUD:raise A
 k=(tuple(B),s);e=TT.get(k)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1:a=max(a,e[2])
  elif e[1]==2:b=min(b,e[2])
  if a>=b:return e[2]
 ao=a;bo=b
 if d<=0:return Q(B,s,a,b)
 m=G(B,s)
 if not m:return pl-10000
 def ck(x):
  v=0
  for a2,b2 in zip(x,x[1:]):
   if abs((b2>>2)-(a2>>2))==2:v+=abs(B[(a2+b2)//2])
  return -v
 m.sort(key=ck)
 if e and e[3] in m:m.remove(e[3]);m.insert(0,e[3])
 bv=-10**9;bm=m[0]
 for x in m:
  w=ap(B,x)
  try:v=-S(B,-s,d-1,-b,-a,pl+1)
  finally:un(B,w)
  if v>bv:bv=v;bm=x
  if v>a:a=v
  if a>=b:break
 if len(TT)>120000:TT.clear()
 TT[k]=(d,2 if bv<=ao else 1 if bv>=bo else 0,bv,bm)
 return bv
def R(B,s):
 global N
 m=G(B,s)
 if len(m)==1:return m[0]
 bm=m[0];N=0
 for d in range(1,14):
  try:
   a=-10**9;bv=-10**9;lm=None
   for x in m:
    w=ap(B,x)
    try:v=-S(B,-s,d-1,-10**9,-a,1)
    finally:un(B,w)
    if v>bv:bv=v;lm=x
    if v>a:a=v
   bm=lm
  except A:break
 return bm
def sq(i):
 r=i>>2
 return chr(97+(i&3)*2+(r&1))+str(r+1)
def post(p,o):
 q=u.Request(U+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 try:
  with u.urlopen(q,timeout=9) as r:return json.loads(r.read())
 except Exception:return {'e':1}
def play(g):
 B=[0]*32
 for i,ch in enumerate(g['position'][:32]):B[i]=MP[ch]
 s=1 if g['colour']=='black' else -1
 bm=R(B,s)
 for x in [bm]+[y for y in G(B,s) if y!=bm]:
  r=post('/move',{'game':g['game'],'move':''.join(sq(i) for i in x)})
  if 'e' not in r:return r
 for mv in g.get('legal_moves') or []:
  r=post('/move',{'game':g['game'],'move':mv})
  if 'e' not in r:return r
 post('/resign',{'game':g['game']})
 return post('/game',{})
er=0
while True:
 g=post('/game',{})
 if g.get('status')=='done':break
 if 'e' in g:
  er+=1
  if er>5:break
  continue
 er=0
 while g.get('status')=='your_move':
  g=play(g)
