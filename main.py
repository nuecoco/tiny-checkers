import json,os,urllib.request
U=os.environ["MAKEFUN_ENV_URL"]
E=[-1]*128
J=[-1]*128
R=(15<<28,15)
D=[0,1,3,6,10,15,22,0]
A=[0]*32
G=[0]*32
for s in range(32):
 r=s//4;f=(s%4)*2+s//4%2
 for d in range(4):
  dr=1 if d<2 else -1;df=-1 if d%2==0 else 1;r1=r+dr;f1=f+df
  if 0<=r1<8 and 0<=f1<8:E[s*4+d]=r1*4+(f1>>1)
  r2=r+2*dr;f2=f+2*df
  if 0<=r2<8 and 0<=f2<8:J[s*4+d]=r2*4+(f2>>1)
 A[s]=D[r]+3*(1<r<6 and 1<f<6)-(f==0 or f==7)
 c=min(f,7-f)+min(r,7-r);G[s]=3*c-6
X=99999
T={}
H=[0]*2048;Y=[0]*128
C=[0]
Z=[0]
def j(sq,kg,oc,th,t,st,m,c,s,pl=None,pa=None,J=J,E=E):
 a=2*(s and not kg)
 b=3-2*(not s and not kg)
 f=0;o=sq*4
 for w in range(a,b+1):
  l=J[o+w]
  if l<0 or oc>>l&1:continue
  n=E[o+w]
  if not th>>n&1:continue
  f=1;t2=t|1<<n
  if not kg and R[s]>>l&1:
   m.append(st|l<<5|1024);c.append(t2)
   if pl is not None:pl.append(pa+(l,))
  else:j(l,kg,oc^1<<n,th^1<<n,t2,st,m,c,s,pl,pa+(l,) if pl is not None else None)
 if not f and t:
  m.append(st|sq<<5);c.append(t)
  if pl is not None:pl.append(pa)
def g(B,W,K,s,pl=None,E=E):
 us=B if s==0 else W
 th=W if s==0 else B
 oc=B|W
 m=[];c=[]
 x=us
 while x:
  q=(x&-x).bit_length()-1;x&=x-1
  j(q,(K>>q)&1,oc^1<<q,th,0,q,m,c,s,pl,(q,) if pl is not None else None)
 if m:return m,c
 x=us
 while x:
  q=(x&-x).bit_length()-1;x&=x-1
  kg=(K>>q)&1
  a=2*(s and not kg)
  b=3-2*(not s and not kg)
  o=q*4
  for w in range(a,b+1):
   t=E[o+w]
   if t>=0 and not oc>>t&1:
    m.append(q|t<<5|1024*(R[s]>>t&1 and not kg));c.append(0)
    if pl is not None:pl.append((q,t))
 return m,c
def e(B,W,K,s,G=G,A=A):
 m=0;p=0
 x=B
 while x:
  i=(x&-x).bit_length()-1;x&=x-1
  if K>>i&1:m+=135;p+=G[i]
  else:m+=100;p+=A[i]
 x=W
 while x:
  i=(x&-x).bit_length()-1;x&=x-1
  j=31-i
  if K>>i&1:m-=135;p-=G[j]
  else:m-=100;p-=A[j]
 n=(B|W).bit_count()
 v=m+p+m*(24-n)//96
 return v if s==0 else -v
def u(B,W,K,s,o,t):
 a=o&31;b=o>>5&31;wk=K>>a&1
 if s==0:W&=~t;B=B&~(1<<a)|1<<b
 else:B&=~t;W=W&~(1<<a)|1<<b
 K&=~t&~(1<<a);K|=(1<<b)*(wk|o>>10&1)
 return B,W,K,1-s
def k(B,W,K,s,d,a,b,p,T=T,H=H,C=C,Z=Z,X=X,Y=Y):
 C[0]+=1
 if C[0]>=9999:Z[0]=1;return 0
 n=(B,W,K,s)
 w=T.get(n)
 tm=tc=0
 if w and w[0]>=d:
  x=w[1]
  if w[2]==1 or w[2]==2 and x>=b or w[2]==3 and x<=a:return x
  tm=w[3];tc=w[4]
 m,c=g(B,W,K,s)
 if not m:return -X+p
 if d<=0 and not c[0]:return e(B,W,K,s)
 l=[]
 for i,o in enumerate(m):
  t=c[i]
  if o==tm and t==tc:v=6000000
  elif t:v=5000000+t.bit_count()*100+(t&K and 10)+(o>>10&1)
  elif o==Y[p]:v=5500000
  elif o>1023:v=4000000
  else:v=H[s<<10|(o&31)<<5|o>>5&31]
  l.append((v,i))
 l.sort(key=lambda z:-z[0])
 a0=a;bs=-X-1;bm=m[0];bc=0
 for mi,(_,i) in enumerate(l):
  o=m[i];t=c[i]
  P,Q,V,z=u(B,W,K,s,o,t)
  rd=mi>2 and d>2 and not t
  x=-k(P,Q,V,z,d-1-2*rd,-b,-a,p+1)
  if rd and not Z[0] and x>a:x=-k(P,Q,V,z,d-1,-b,-a,p+1)
  if Z[0]:return 0
  if x>bs:bs=x;bm=o;bc=t
  if x>a:a=x
  if a>=b:
   if not t and o<1024:H[s<<10|(o&31)<<5|o>>5&31]+=d*d+1;Y[p]=o
   break
 T[n]=(d,bs,1+(bs>=b)+(bs<=a0)*2,bm,bc)
 return bs
def r(B,W,K,s,m,c):
 if len(m)==1:return m[0],c[0]
 n=[[a,b,0] for a,b in zip(m,c)]
 b=(m[0],c[0])
 for d in range(64):
  C[0]=0;Z[0]=0;a=-X-1
  for v in n:
   P,Q,V,z=u(B,W,K,s,v[0],v[1])
   x=-k(P,Q,V,z,d,-X-1,-a,1)
   if Z[0]:break
   v[2]=x
   if x>a:a=x
  if Z[0]:break
  n.sort(key=lambda z:-z[2])
  b=(n[0][0],n[0][1])
  if n[0][2]>=X-128:break
 return b
def o(p,b,R=urllib.request):
 req=R.Request(U+p,data=json.dumps(b).encode())
 with R.urlopen(req) as r:return json.load(r)
def h(z):
 p=z["position"]
 B=0;W=0;K=0
 for i,ch in enumerate(p[:32]):
  B|=(ch in 'bB')<<i;W|=(ch in 'wW')<<i;K|=(ch in 'BW')<<i
 s=0 if p[33]=='b' else 1
 lg=z["legal_moves"]
 if len(lg)==1:return lg[0]
 pl=[];m,c=g(B,W,K,s,pl)
 o,t=r(B,W,K,s,m,c)
 pa=next((pl[i] for i in range(len(m)) if m[i]==o and c[i]==t),None)
 if pa is None:return lg[0]
 w=''.join("abcdefgh"[(x%4)*2+x//4%2]+str(x//4+1) for x in pa)
 return w if w in lg else lg[0]
while True:
 z=o("/game",{})
 if z["status"]=="done":break
 while z["status"]=="your_move":
  z["move"]=h(z);z=o("/move",z)
