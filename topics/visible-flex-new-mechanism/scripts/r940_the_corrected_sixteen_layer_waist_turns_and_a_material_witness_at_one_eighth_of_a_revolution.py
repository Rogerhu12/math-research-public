"""Enclose the tangent and the strict projection of every corrected sixteen-layer waist.
Use exact input mirrors and the reflected material tangent in each interval.
"""
import static_gram as g
from static_gram import A,pi,unit,operators,exact,ctx,bycontrol
import numpy as np
import json,hashlib,sys,math,time
from fractions import Fraction as F
from pathlib import Path
ctx.prec=184
def frac(r):return A(r.numerator)/r.denominator
def report(name,**kw):print(name,json.dumps(kw),flush=True)
def load(v):
 p=Path(v['input'])
 assert hashlib.sha256(p.read_bytes()).hexdigest()==v['sha']
 return np.load(p,allow_pickle=False)
cfg=json.loads(Path(sys.argv[1]).read_text())
raw,extra=[load(p) for p in cfg['sources'][:2]]
scale=exact(raw['x'][0]).exp()
C=scale*A(str(cfg['perimeter_scale']))
V,_,_,n=bycontrol(cfg,raw)
w=[z[:n] for z in V]
tables=[[],[],[]];modules=[4096]
for i,j in enumerate(cfg["corrections"]):
 pts=sorted(set(cfg["knots"]+j['add']))
 m=j['angular'];modules.append(m)
 x=extra['level'+str(i)];p=0
 h=A(str(pts[1]));k=A(str(pts[2]))
 d=h/(h+k)
 for disk in cfg["ids"]:
  T=operators(pts,m,disk==18)
  L=T[0].shape[1]
  data=[]
  for B in T[:2]:
   assert np.max(np.diff(B.indptr))<=1 and np.all(abs(B.data)==1.)
   Y=(B@x[p:p+L]).reshape(len(pts)+2,m+3)
   assert np.array_equal(Y[0],Y[2])
   y=[d*exact(a)+(1-d)*exact(b) for a,b in zip(Y[0],Y[1])]
   a=[v-u for u,v in zip(y,y[1:])]
   b=[v-u for u,v in zip(a,a[1:])]
   data.append((a,b))
  p+=L
  tables[[0,9,18].index(disk)].append((m,data))
 assert p==len(x)
cuts=sorted({F(k,m) for m in modules for k in range(m+1)})
def jet(j,u,v):
 s=frac(u).union(frac(v));t=pi/2*s
 alpha=t;speed=A(1)
 for k,a in enumerate(w[j],1):
  z=2*k*t;alpha+=a*z.sin()/(2*k);speed+=a*z.cos()
 co=alpha.cos();si=alpha.sin()
 X=[-C*si,C*co];Y=[-C*speed*co,-C*speed*si]
 for m,D in tables[j]:
  k=int(u*m)
  assert k<m and v*m<=k+1
  p=m*s-k;q=1-p
  L=2*m/pi
  for a,(f,h) in enumerate(D):
   X[a]+=L*(f[k+1]-q*q/2*h[k]+p*p/2*h[k+1])
   Y[a]+=L*L*(h[k]+p*(h[k+1]-h[k]))
 return X,Y

records=[]
S=A(0);hit=-1;post=A(100);start=A(100);dot=A(100);dmin=A(100);dmax=A(-100);anchor=A(100)
for j,(u,v) in enumerate(zip(cuts,cuts[1:])):
 T=[jet(k,u,v)[0] for k in range(3)]
 U=[jet(k,1-v,1-u)[0] for k in range(2)]
 T.extend([(-b,-a) for a,b in reversed(U)])
 for i,(a,b) in enumerate(T):
  for c,d in T[:i]:
   z=a*c+b*d
   if z.lower()<dot:dot=z.lower()
  if b-a<dmin or (b-a).lower()<dmin:dmin=(b-a).lower()
  if a.upper()>dmax:dmax=a.upper()
  if -b.upper()>dmax or (-b).upper()>dmax:dmax=(-b).upper()
 m=min(b.lower() for _,b in T)
 if hit<0:
  if m<start:start=m
 else:
  if m<post:post=m
 S+=pi/2*frac(v-u)*m
 if hit<0 and S>A('.307'):
  hit=j;anchor=S
 if hit>=0 and S.lower()<anchor.lower():anchor=S
line=dict(first=hit,before=str(start),after=str(post),lower=str(anchor),end=str(S),min_dot=str(dot),min_proj=str(dmin),max_neg=str(dmax))
report("REPORT",**line);records.append(line)
out=json.dumps(records).encode()
Path('waist-signs.json').write_bytes(out)
report("HASH",sha=hashlib.sha256(out).hexdigest(),count=len(cuts)-1)
