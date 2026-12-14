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
for k in range(3):
 counts=[0,0,0,0,0]
 lo=[1.e30]*4
 def prove(u,v,level):
  (a,b),(c,d)=jet(k,u,v)
  (e,f),_=jet(k,1-v,1-u)
  dot=-a*f-b*e
  yes=(a<A('.01') and b>A('-.01') and b-a>A('.8') and
       (u>=F(1,16) or b>A('.7')) and (v<=F(15,16) or a<A('-.7')))
  if level<10 and ((not yes) or not dot>0):
   m=(u+v)/2
   prove(u,m,level+1);prove(m,v,level+1);return
  counts[0]+=1
  if not yes:counts[2]+=1
  if not dot>0:counts[3]+=1
  counts[4]=max(counts[4],level)
  for i,s in enumerate([b-a,-a,b,dot]):lo[i]=min(lo[i],float(s.lower()))
 for u,v in zip(cuts,cuts[1:]):prove(u,v,0)
 z=jet(k,F(1,2),F(1,2))[0]
 cos=-2*z[0]*z[1]/(z[0]**2+z[1]**2)
 line=dict(id=[0,9,18][k],minimum=lo,counts=counts,cos=str(cos))
 report("REPORT",**line);records.append(line)
 assert max(counts[1:4])==0
 if k==0:assert cos<A('.40')
out=json.dumps(records).encode()
Path('waist-signs.json').write_bytes(out)
report("HASH",sha=hashlib.sha256(out).hexdigest(),count=len(cuts)-1)
