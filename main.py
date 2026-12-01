import json as j,os,random,urllib.request as u
Q=os.environ["MAKEFUN_ENV_URL"]
S=[]
for i in range(32):
 r=i//4;f=i%4*2+r%2;a=[]
 for d,e in((-1,-1),(-1,1),(1,-1),(1,1)):
  x=r+d;y=f+e;a.append(x*4+(y-x%2)//2 if 0<=x<8 and 0<=y<8 else -1)
 S.append(a)
J=[tuple((S[S[i][d]][d],S[i][d])if S[i][d]>=0 else(-1,-1)for d in range(4))for i in range(32)]
A=[chr(97+i%4*2+(i//4)%2)+str(i//4+1)for i in range(32)]
CM={'b':1,'B':2,'w':-1,'W':-2}
M=[6*(i//4)+(12 if i//4==0 else 0)for i in range(32)]
V=[[-150]*32,[-(100+M[31-i])for i in range(32)],0,[100+M[i]for i in range(32)],[150]*32]
R=random.Random(20261201)
Z=[[R.getrandbits(64)for _ in range(32)]for _ in range(5)]
B=[0]*32;E=0;H=0;T=1;C=[0];G=30000;O={};X=[]
D=[range(4),range(2),0,range(2,4),range(4)]
L=[[0,0]for _ in range(64)]
W=[[0]*32 for _ in range(32)]
class AB(Exception):pass
def prs(p):
 global B,E,H,T
 a=p.split();B=[0]*32;E=0;H=0;X.clear()
 for i,c in enumerate(a[0]):
  q=CM.get(c,0)
  if q:B[i]=q;E+=V[q+2][i];H^=Z[q+2][i]
 T=1 if a[1]=='b' else -1
 return int(a[2])
def mk(m):
 global E,H
 f,t,c,r=m;p=B[f];X.append((f,t,c,p));H^=Z[p+2][f];E-=V[p+2][f];B[f]=0
 for s,q in c:H^=Z[q+2][s];E-=V[q+2][s];B[s]=0
 q=2 if p==1 and r else-2 if p==-1 and r else p;B[t]=q;H^=Z[q+2][t];E+=V[q+2][t]
def un():
 global E,H
 f,t,c,p=X.pop();q=B[t];H^=Z[q+2][t];E-=V[q+2][t];B[t]=0
 for s,v in c:B[s]=v;H^=Z[v+2][s];E+=V[v+2][s]
 B[f]=p;H^=Z[p+2][f];E+=V[p+2][f]
def jd(u,c,p,s,o,w):
 v=False
 for d in D[p+2]:
  l,n=J[u][d]
  if l<0:continue
  q=B[n]
  if q*s>=0 or B[l]:continue
  B[u]=0;B[n]=0;B[l]=p
  if(p==1 and l>27)or(p==-1 and l<4):o.append((w,l,c+((n,q),),True))
  else:jd(l,c+((n,q),),p,s,o,w)
  B[u]=p;B[n]=q;B[l]=0;v=True
 if not v and c:o.append((w,u,c,False))
def gen(s):
 o=[]
 for q in range(32):
  p=B[q]
  if p*s>0:jd(q,(),p,s,o,q)
 if o:return o
 for q in range(32):
  p=B[q]
  if p*s<=0:continue
  for d in D[p+2]:
   t=S[q][d]
   if t<0 or B[t]:continue
   o.append((q,t,(),(p==1 and t>27)or(p==-1 and t<4)))
 return o
def ord(m,t,p):
 return sorted(m,key=lambda x:-((1000000 if t is not None and x[:2]==t else 0)+sum(3000 if abs(q)==2 else 1000 for _,q in x[2])+(500 if x[3] else 0)+(9000 if L[p][0]==(x[0],x[1]) else 8000 if L[p][1]==(x[0],x[1]) else 0)+W[x[0]][x[1]]))
def sr(d,a,b,p,n,s):
 C[0]+=1
 if C[0]>G:raise AB
 if n>=40:return 0
 k=(H,n,s);e=O.get(k)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=b:return e[2]
  if e[1]==2 and e[2]<=a:return e[2]
 if d<=0:
  v=s*E
  if v>=b:return b
  if v>a:a=v
  m=gen(s)
  if not m:return -99990+p
  if not m[0][2]:return a
  for x in m:
   mk(x);v=-sr(d-1,-b,-a,p+1,0,-s);un()
   if v>=b:return b
   if v>a:a=v
  return a
 m=gen(s)
 if not m:return -99990+p
 m=ord(m,e[3] if e else None,p)
 v=-10**9;z=None;f=a;t=False
 for x in m:
  mk(x);w=-sr(d-1,-b,-f,p+1,0 if x[2] else n+1,-s);un()
  if w>v:v=w;z=x
  if w>f:f=w
  if f>=b:
   if not x[2]:L[p][1]=L[p][0];L[p][0]=(x[0],x[1]);W[x[0]][x[1]]+=d*d
   t=True;break
 if abs(v)<90000 and len(O)<300000:O[k]=(d,1 if t else 0 if v>a else 2,v,(z[0],z[1]))
 return v
def ms(m):
 f,t,c,r=m;o=[f];u=f
 for s,q in c:
  d=S[u].index(s);o.append(S[s][d]);u=S[s][d]
 if not c:o.append(t)
 return ''.join(A[x]for x in o)
def ch(p,l,y=0):
 global G
 G=30000-10000*min(y//80,2)
 nc=prs(p);s=T;m=gen(s)
 if len(m)==1:return ms(m[0])
 C[0]=0;b=m[0]
 for d in range(1,13):
  try:
   a=-10**9;v=-10**9;z=m[0];e=O.get((H,nc,s))
   for x in ord(m,e[3] if e else None,0):
    mk(x);w=-sr(d-1,-10**9,-a,1,0 if x[2] else nc+1,-s);un()
    if w>v:v=w;z=x
    if w>a:a=w
  except AB:break
  b=z
 return ms(b)
def post(p,b):
 r=u.Request(Q+p,data=j.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r)as x:return j.load(x)
 except Exception:return None
def main():
 while True:
  g=post('/game',{})
  if not g or g.get('status')=='done':break
  while g and g.get('status')=='your_move':
   g=post('/move',{'game':g['game'],'move':ch(g['position'],g['legal_moves'],g.get('plies',0))})or post('/move',{'game':g['game'],'move':g['legal_moves'][0]})
main()
