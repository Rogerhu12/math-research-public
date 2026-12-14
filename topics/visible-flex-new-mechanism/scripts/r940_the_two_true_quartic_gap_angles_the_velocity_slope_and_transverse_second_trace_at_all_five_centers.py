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
V,seam,_,n=bycontrol(cfg,raw)
length=A(str(cfg["length"]));radius=A(".298653")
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
  for z,B in enumerate(T):
   assert np.max(np.diff(B.indptr))<=1 and np.all(abs(B.data)==1.)
   Y=(B@x[p:p+L]).reshape(len(pts)+2,m+3)
   if z==2:
    assert np.array_equal(Y[0],-Y[2]) and not np.any(Y[1])
    data.append((None,None,[3*exact(a)/(h+k) for a in Y[2]]))
    continue
   assert np.array_equal(Y[0],Y[2])
   y=[d*exact(a)+(1-d)*exact(b) for a,b in zip(Y[0],Y[1])]
   a=[v-u for u,v in zip(y,y[1:])]
   b=[v-u for u,v in zip(a,a[1:])]
   data.append((a,b,[6*(exact(r)-exact(s))/(h*(h+k)) for r,s in zip(Y[0],Y[1])]))
  p+=L
  tables[[0,9,18].index(disk)].append((m,data))
 assert p==len(x)
fine=sorted(set(cfg["knots"]+sum([s["add"] for s in cfg["corrections"]],[])))
pts=sorted(set(fine[::3])|set(cfg['knots'])|set(cfg['corrections'][0]['add'])|{fine[-1]})
assert len(pts)==142
m=56;modules.append(m)
W=operators(pts,m,False)
fp=Path('velocity.npy')
assert hashlib.sha256(fp.read_bytes()).hexdigest()=='43e70a86ca40c33b76615c3705e9d20a7c5e659152b88ee006ed6c63f747c718'
vel=np.load(fp,allow_pickle=False)
assert vel.shape==(3,W[0].shape[1])
h=A(str(pts[1]));k=A(str(pts[2]))
d=h/(h+k)
for i,tb in enumerate(tables):
 data=[]
 for B in W[:2]:
  assert np.max(np.diff(B.indptr))<=1 and np.all(abs(B.data)==1.)
  Y=(B@vel[i]).reshape(len(pts)+2,m+3)
  assert np.array_equal(Y[0],Y[2])
  y=[d*exact(a)+(1-d)*exact(b) for a,b in zip(Y[0],Y[1])]
  a=[v-u for u,v in zip(y,y[1:])]
  b=[v-u for u,v in zip(a,a[1:])]
  data.append((a,b,[A(0)]*len(y)))
 tb.append((m,data))
cuts=sorted({F(k,m) for m in modules for k in range(m+1)})
def jet(j,u,v):
 s=frac(u).union(frac(v));t=pi/2*s
 alpha=t;speed=A(1)
 for k,a in enumerate(w[j],1):
  z=2*k*t;alpha+=a*z.sin()/(2*k);speed+=a*z.cos()
 co=alpha.cos();si=alpha.sin()
 X=[-C*si,C*co];Y=[-C*speed*co,-C*speed*si]
 I=length*length*C/speed*sum(a*(4*k*t).cos() for k,a in enumerate(seam))
 Z=[-co*I,-si*I,length*scale]
 P=[A(0),A(0)];Q=[A(0),A(0)]
 for ix,(m,D) in enumerate(tables[j]):
  y0=unit/2 if ix==16 else A(1)
  k=int(u*m)
  assert k<m and v*m<=k+1
  p=m*s-k;q=1-p
  L=2*m/pi
  for a,(f,h,G) in enumerate(D):
   x,y,z,d=G[k:k+4]
   Z[a]+=y+(z-y)*p+((x-2*y+z)*q**3+(d-2*z+y)*p**3)/6
   if a==2:continue
   P[a]+=y0*L*(f[k+1]-q*q/2*h[k]+p*p/2*h[k+1])
   Q[a]+=y0*L*L*(h[k]+p*(h[k+1]-h[k]))
 a,b=X[0]+P[0],X[1]+P[1]
 c,d=Y[0]+Q[0],Y[1]+Q[1]
 r=(C*C+sum(P[i]*(2*X[i]+P[i]) for i in range(2))).sqrt()
 rp=sum(P[i]*Y[i]+Q[i]*(X[i]+P[i]) for i in range(2))/r
 cur=(C*C*speed+P[0]*Y[1]-P[1]*Y[0]+a*Q[1]-b*Q[0])/r**3
 return (a,b,r,rp,cur,*Z)

mx=[A(-100)]*10
assert len(cfg['corrections'])==16
seen=depth=0
def check(u,v,L):
 global seen,depth
 lines=[jet(j,u,v) for j in range(3)]
 rhs=[jet(j,1-v,1-u) for j in range(3)]
 slopes=[x[3] for x in lines]+[-x[3] for x in rhs]
 spread=max(z.upper() for z in slopes)-min(z.lower() for z in slopes)
 values=[]
 for i,(a,b,c,h,k,x,y,l) in enumerate(lines):
  vals=[-c,c,abs(h),abs(k)*radius,(x*x+y*y).sqrt()*radius/l**2,-l,l,spread]
  if i<2:
   z,r,q=lines[i+1][:3]
   values.append((8+i,-(a*z+b*r)/(c*q)))
  for j,t in enumerate(vals):values.append((j,t))
 caps=[-1,1.015,.10,.992,1.18,-2,2.22,.012,-.7,-.7]
 if any(not t.is_finite() or not t<A(str(caps[j])) for j,t in values):
  if L<12:
   p=(u+v)/2
   check(u,p,L+1);check(p,v,L+1);return
  assert all(t.is_finite() for j,t in values),(u,v,values)
 for j,t in values:
  if mx[j]<t.upper():mx[j]=t.upper()
 seen+=1;depth=max(depth,L)
for u,v in zip(cuts,cuts[1:]):check(u,v,0)
report("COUNTS",leaves=seen,depth=depth)
assert mx[0]<0 and mx[5]<0
report("REPORT",span=len(cuts)-1,mx=[str(t) for t in mx])
out=json.dumps([str(t) for t in mx]).encode()
Path("waist-signs.json").write_bytes(out)
report("HASH",sha=hashlib.sha256(out).hexdigest())
