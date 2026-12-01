import os,json,urllib.request
U=os.environ.get('MAKEFUN_ENV_URL','')
def post(p,d):
 q=urllib.request.Request(U+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 try:return json.loads(urllib.request.urlopen(q).read())
 except Exception as e:
  try:return json.loads(e.read())
  except Exception:return{'error':str(e)}
NM=['a1','c1','e1','g1','b2','d2','f2','h2','a3','c3','e3','g3','b4','d4','f4','h4','a5','c5','e5','g5','b6','d6','f6','h6','a7','c7','e7','g7','b8','d8','f8','h8']
def sq(f,r):
 return None if f<0 or f>7 or r<1 or r>8 or (f+r)%2==0 else (r-1)*4+f//2
NB=[];JP=[]
for i,s in enumerate(NM):
 f=ord(s[0])-97;r=int(s[1]);n=[];j=[]
 for a,b in((1,1),(1,-1),(-1,1),(-1,-1)):
  t=sq(f+a,r+b)
  if t is not None:n.append(t)
  m=sq(f+a,r+b);l=sq(f+2*a,r+2*b)
  if m is not None and l is not None:j.append((m,l))
 NB.append(n);JP.append(j)
def gen(b,s):
 me='bB' if s=='b' else 'wW';fo='wW' if s=='b' else 'bB';fw=1 if s=='b' else -1;lr=8 if s=='b' else 1;cp=[]
 def dfs(bd,p,pa,tk):
  pc=bd[p];kg=pc.isupper();ex=False
  for m,l in JP[p]:
   if bd[m] in fo and bd[l]=='.' and(kg or(l//4-p//4)==2*fw):
    ex=True;nb=bd[:];nb[m]='.';nb[p]='.';nb[l]=pc
    if not kg and l//4+1==lr:cp.append((pa+[l],tk+[m]))
    else:dfs(nb,l,pa+[l],tk+[m])
  if not ex and tk:cp.append((pa,tk))
 for i,c in enumerate(b):
  if c in me:dfs(b,i,[i],[])
 if cp:return cp
 mv=[]
 for i,c in enumerate(b):
  if c in me:
   for t in NB[i]:
    if b[t]=='.' and(c.isupper() or(t//4-i//4)==fw):mv.append(([i,t],[]))
 return mv
def appl(b,p,t,s):
 nb=b[:];pc=nb[p[0]]
 for m in t:nb[m]='.'
 nb[p[0]]='.';nb[p[-1]]=pc.upper() if pc.islower() and p[-1]//4+1==(8 if s=='b' else 1) else pc
 return nb
def ev(b,s):
 t=0
 for i,c in enumerate(b):
  if c!='.':
   r=i//4+1;f=(i%4)*2+(0 if r%2 else 1);v=100 if c.islower() else 180
   a=(r-1) if c in 'bB' else 8-r
   p=a*8+(6 if 2<=f<=5 else 0) if c.islower() else(6 if 2<=f<=5 else 0)
   t+=v+p if c in 'bB' else-(v+p)
 return t if s=='b' else-t
N=0;TT={}
class A(Exception):pass
def qs(b,s,a,be,pl,ms=None):
 global N
 if ms is None:
  ms=gen(b,s)
  if not ms:return-100000+pl
 v=ev(b,s)
 if v>=be:return v
 if v>a:a=v
 cp=[m for m in ms if m[1]]
 if not cp:return v
 for p,t in sorted(cp,key=lambda m:-len(m[1])):
  N+=1
  if N>18000:raise A
  x=-qs(appl(b,p,t,s),'w' if s=='b' else 'b',-be,-a,pl+1)
  if x>v:v=x
  if v>a:a=v
  if a>=be:break
 return v
def srch(b,s,d,a,be,pl,nc):
 global N
 N+=1
 if N>18000:raise A
 if nc>=40:return 0
 ms=gen(b,s)
 if not ms:return-100000+pl
 if d<=0:return qs(b,s,a,be,pl,ms)
 k=(''.join(b),s,d)
 if k in TT:return TT[k]
 v=-1000000;ao=a
 for p,t in sorted(ms,key=lambda m:-len(m[1])):
  x=-srch(appl(b,p,t,s),'w' if s=='b' else 'b',d-1,-be,-a,pl+1,nc+1 if not t else 0)
  if x>v:v=x
  if v>a:a=v
  if a>=be:break
 if ao<v<be:TT[k]=v
 return v
def best(b,s,nc,legal):
 global N
 ms=gen(b,s)
 if not ms:return None
 def st(m):return ''.join(NM[i] for i in m[0])
 N=0;TT.clear();od=sorted(ms,key=lambda m:(-len(m[1]),st(m)));bv=od[0];d=1
 try:
  while d<=24:
   v=-1000000;a=-1000000;bm=od[0]
   for m in od:
    x=-srch(appl(b,m[0],m[1],s),'w' if s=='b' else 'b',d-1,-1000000,-a,1,nc+1 if not m[1] else 0)
    if x>v:v=x;bm=m
    if v>a:a=v
   bv=bm;d+=1
   if N>9000:break
 except A:pass
 r=st(bv)
 return r if r in legal else(legal[0] if legal else r)
def main():
 f=0
 while True:
  g=post('/game',{})
  if 'error' in g:
   f+=1
   if f>5:return
   continue
  f=0
  if g.get('status')=='done':return
  n=g.get('game')
  while g.get('status')=='your_move':
   q=g['position'].split();b=list(q[0]);s=q[1];nc=int(q[2]);lg=g.get('legal_moves') or[];tr=set()
   mv=lg[0] if len(lg)==1 else best(b,s,nc,lg)
   while mv is not None:
    tr.add(mv);g=post('/move',{'game':n,'move':mv})
    if 'error' not in g:break
    nx=[m for m in lg if m not in tr]
    mv=nx[0] if nx else None
   if mv is None:
    g=post('/resign',{'game':n});break
main()
