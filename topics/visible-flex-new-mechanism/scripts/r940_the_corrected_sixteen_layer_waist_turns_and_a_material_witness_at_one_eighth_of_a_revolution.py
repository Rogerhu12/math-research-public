"""Enclose the tangent and the turn of every corrected sixteen-layer waist.
No time coordinate or interpolation is used in this input check.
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
   X[a]+=L*(q*q/2*f[k]+(A('.5')+p*q)*f[k+1]+p*p/2*f[k+2])
   Y[a]+=L*L*(q*h[k]+p*h[k+1])
 return X,Y
records=[]
for k in range(3):
 low=10.;high=0.;marg=100.;bad=[]
 for i,(u,v) in enumerate(zip(cuts,cuts[1:])):
  (a,b),(c,d)=jet(k,u,v)
  turn=a*d-b*c
  low=min(low,float(turn.lower()))
  high=max(high,float(turn.upper()))
  if not turn>0:bad.append(i)
  if i>=1 and i+2<len(cuts):marg=min(marg,float(min((-a).lower(),b.lower())))
 z=jet(k,F(1,2),F(1,2))[0]
 cos=-2*z[0]*z[1]/(z[0]**2+z[1]**2)
 line=dict(id=[0,9,18][k],lo=low,hi=high,miss=len(bad),sign=marg,samples=bad[:6],cos=str(cos))
 report("REPORT",**line);records.append(line)
 if k==0:assert cos<A('.74')
out=json.dumps(records).encode()
Path('waist-signs.json').write_bytes(out)
report("HASH",sha=hashlib.sha256(out).hexdigest(),count=len(cuts)-1)
