"""Exact coefficient sum enclosure for a physical Cartesian polynomial disk."""
import json,sys
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
def add(*ps):
 z=defaultdict(F)
 for p in ps:
  for i,c in p.items():z[i]+=c
 return {i:c for i,c in z.items() if c}
def mul(s,t):
 z=defaultdict(F)
 for (i,j),c in s.items():
  for (k,l),d in t.items():z[i+k,j+l]+=c*d
 return dict(z)
def scale(s,c):return {i:c*v for i,v in s.items()}
def derivative(s,axis):
 return {(i-(axis==0),j-(axis==1)):(i if axis==0 else j)*v for (i,j),v in s.items() if (i if axis==0 else j)}

def exact_poly(polar,raw):
 t=json.loads(Path(polar).read_bytes());raw=json.loads(Path(raw).read_bytes());R=F.from_float(float.fromhex(raw['R_hex']));W=F.from_float(float.fromhex(raw['W_hex']));a=F(9,500);p=[]
 for row in t:
  q=defaultdict(F)
  for i,j,v in row:q[i,j]+=F.from_float(v)*a**(i+j-1)
  p.append(dict(q))
 I={(0,0):F(1)};r={(2,0):F(1),(0,2):F(1)};u=add(I,scale(r,-F(2,3)*(a/R)**2),scale(mul(r,r),F(1,5)*(a/R)**4));k=scale(mul(u,u),(F(15,8)*a*W/R)**2);G=[add(I,mul({(2,0):F(1)},k)),mul({(1,1):F(1)},k),add(I,mul({(0,2):F(1)},k))];b=[]
 for (i,j),g in zip([(0,0),(0,1),(1,1)],G):
  e=add(scale(g,-1),*[mul(derivative(q,i),derivative(q,j)) for q in p]);b.append(sum(map(abs,e.values())))
 return max(b[0]+b[1],b[1]+b[2])

"""Directed Wiener arithmetic for the entire Hermite-sewn Cartesian polar disk."""
import sys,json,hashlib,subprocess
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from math import comb
Q=1<<148
N=72
def ceil(x):return -((-x.numerator)//x.denominator)
@lru_cache(None)
def weight(i):return ceil(F(Q)*F(129,128)**abs(i))
def ceildiv(a,b):return -((-a)//b)
def wsum(c):return sum(ceildiv((abs(a)+abs(b))*weight(j),Q) for j,(a,b) in c.items())
class A:
 def __init__(self,words=None,err=0):
  self.words=words or {};self.err=err
 @staticmethod
 def from_exact(d):
  c={};e=0
  for i,(x,y) in d.items():
   x,y=F(x)*Q,F(y)*Q
   a,b=round(x),round(y)
   if abs(i)>N:e+=ceil((abs(x)+abs(y))*weight(i)/Q);continue
   if a or b:c[i]=a,b
   e+=ceil((abs(x-a)+abs(y-b))*weight(i)/Q)
  return A(c,e)
 def __add__(x,y):
  if not isinstance(y,A):y=num(y)
  c=x.words.copy()
  for i,(ar,ai) in y.words.items():
   br,bi=c.get(i,(0,0));c[i]=br+ar,bi+ai
  return A(c,x.err+y.err)
 __radd__=__add__
 def __neg__(x):return A({i:(-u,-v) for i,(u,v) in x.words.items()},x.err)
 def __sub__(x,y):return x+(-y)
 def __rsub__(x,y):return -x+y
 def norm(x):return wsum(x.words)+x.err
 def __mul__(x,y):
  if not isinstance(y,A):return x.scalar(y)
  c={};e=ceildiv(x.err*y.norm()+y.err*wsum(x.words),Q)
  for i,(a,b) in x.words.items():
   if not (a or b):continue
   for j,(d,f) in y.words.items():
    if not (d or f):continue
    k=i+j;u,v=c.get(k,(0,0));c[k]=u+a*d-b*f,v+a*f+b*d
  out={}
  for i,(a,b) in c.items():
   if abs(i)>N:e+=ceildiv((abs(a)+abs(b))*weight(i),Q*Q);continue
   d=(a+Q//2)//Q;f=(b+Q//2)//Q
   if d or f:out[i]=d,f
   e+=ceildiv((abs(d*Q-a)+abs(f*Q-b))*weight(i),Q*Q)
  return A(out,e)
 __rmul__=__mul__
 def scalar(x,v):
  v=F(v);c={};e=ceil(x.err*abs(v))
  for i,(a,b) in x.words.items():
   u,d=round(v*a),round(v*b)
   if u or d:c[i]=u,d
   e+=ceil((abs(v*a-u)+abs(v*b-d))*weight(i)/Q)
  return A(c,e)
 def upper(x):return F(x.norm(),Q)
def num(x):return A.from_exact({0:(x,0)})
I=num(1);zero=num(0);imag=A.from_exact({0:(0,1)})
def arc(d):
 D={0:(F(d['constant']),0)}
 for k,(a,b) in enumerate(zip(d['cos'],d['sin']),1):
  D[k]=F(a)/2,-F(b)/2;D[-k]=F(a)/2,F(b)/2
 return A.from_exact(D)
def arc_d(d):
 return arc({'constant':0.,'cos':[F(k)*F(v) for k,v in enumerate(d['sin'],1)],'sin':[-F(k)*F(v) for k,v in enumerate(d['cos'],1)]})
def analytic(d,exponent):
 # Binomial (1+d)^p or exponential. Here |coefficient| <=1 in both series.
 v=d.upper()
 if v>=F(1,4):raise ValueError(v)
 s=I;power=I;c=F(1)
 for j in range(1,17):
  power=power*d;c=c/j if exponent=='exp' else c*(exponent-(j-1))/j;s=s+power*c
 s.err+=ceil(Q*v**17/(1-v));return s
def power(d,p):return analytic(d-I,p)
def hs(k):return A.from_exact({k:(F(1,2),0),-k:(F(1,2),0)}) if k else I
def sn(k):return A.from_exact({k:(0,-F(1,2)),-k:(0,F(1,2))}) if k else zero
def hj(c,n):
 r=zero
 for j,v in enumerate(c):
  k=2*j
  if n==0:r+=hs(k)*F(v)
  if n==1:r-=sn(k)*(F(v)*k)
  if n==2:r-=hs(k)*(F(v)*k*k)
 return r
def main(field,words,polar,raw):
 w,h,P,rw=[json.loads(Path(p).read_bytes()) for p in (field,words,polar,raw)]
 r=F(9,500);R,W=[F(float.fromhex(rw[k])) for k in ('R_hex','W_hex')];u=r/R
 f=F(15,8)*W*u*(1-F(2,3)*u*u+F(1,5)*u**4)
 # Required scalar is E'/2, where E=1+f^2.
 ep=f*F(15,8)*W/R*(1-u*u)**2;E=1+f*f
 z=hj(w['jets'][0][0],0)+F(w['base']);s=hj(w['jets'][0][1],0);sr=hj(w['jets'][0][2],0)
 st=hj(w['jets'][0][1],1);tau=hj(w['jets'][0][0],1)*(1/r);tt=hj(w['jets'][0][0],2)*(1/r)
 l2=1-tau*tau;ed=l2*E-s*s;il=power(l2,F(-1,2));il2=power(l2,F(-1));sq=power(ed,F(1,2));isq=power(ed,F(-1,2));ied=power(ed,F(-1))
 a=-s*tau*il;b=sq*il;om=(1+s*tt*il2)*isq;bt=b*((-s*st-E*tau*tt)*ied+tau*tt*il2)
 cc=(a*om-bt)*il*(1/r);tr=(st-tau)*(1/r);lr=-tau*tr*il
 dr=l2*(2*ep)-2*s*sr-2*E*tau*tr;ar=-(sr*tau+s*tr)*il-a*lr*il;br=dr*isq*il*F(1,2)-b*lr*il
 corr=arc(h['phase']);exp=analytic(imag*corr,'exp');Et=A.from_exact({1:(0,1)})*exp
 def real(x):return (x+conj(x))*F(1,2)
 def conj(x):return A({-i:(a,-b) for i,(a,b) in x.words.items()},x.err)
 cp=real(Et);sp=real(-imag*Et)
 angular_error=(arc_d(h['x'])-r*power(l2,F(1,2))*cp).upper()+(arc_d(h['y'])-r*power(l2,F(1,2))*sp).upper()
 phase_error=(1+arc_d(h['phase'])-om).upper()
 outer=[[arc(h['x'])-F(h['x0']),arc(h['y'])-F(h['y0']),z],[a*cp+b*sp,a*sp-b*cp,s],
        [ar*cp+br*sp+(-a*sp+b*cp)*cc,ar*sp-br*cp+(a*cp+b*sp)*cc,sr]]
 xx,yy=hs(1),sn(1);xp=[I];yp=[I]
 deg=max(i+j for line in P for i,j,c in line)
 for _ in range(deg):xp.append(xp[-1]*xx);yp.append(yp[-1]*yy)
 errs=[]
 for d in range(3):
  co=[]
  for ax in range(3):
   p=zero
   for i,j,term in P[ax]:
    n=i+j
    if n<d:continue
    factor=[1,n,n*(n-1)][d];p+=xp[i]*yp[j]*(F(term)*r**(n-d)*factor)
   co.append((outer[d][ax]-p).upper())
  errs.append(sum(co))
 # The derivative estimate follows |k| <=128*(129/128)^|k| for every k.
 # For the monomial Hermite basis, the sum of absolute coefficients bounds it on [0,1].
 H=[[0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,F(1,2),-1,F(1,2)]]
 h=r/2;rad=sum(errs[j]*h**(j-1)*sum(i*abs(v) for i,v in enumerate(H[j])) for j in range(3))
 ang=128*sum(errs[j]*h**j*sum(abs(v) for v in H[j]) for j in range(3))/h
 # E>=1 and r>=h. This bounds the relative operator norm of the first-derivative perturbation.
 de=rad+ang
 base=exact_poly(polar,raw)
 gram=base+2*(1+base)*de+de*de
 return dict(Q=str(Q),N=N,weight='129/128',degree=deg,root_position_compatibility=float(angular_error),root_turn_compatibility=float(phase_error),root_position_ceil_at_1e24=ceil(10**24*angular_error),root_turn_ceil_at_1e24=ceil(10**24*phase_error),rim_jet_norm_upper=[float(x) for x in errs],radial=float(rad),angular=float(ang),upper_ceil_at_1e20=ceil(10**20*gram),relative_spectral=float(gram),files=[hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in (field,words,polar,raw)])

"""A global graph test on the actual sewn disk and the whole Cartan annulus."""
from fractions import Fraction as F
from pathlib import Path
import json,sys,math
def q(x):return F(x)
def up(v,scale=10**18):return -((-v.numerator*scale)//v.denominator)
def graph(field,polar,phase,res,guard):
 def read(f):return json.loads(Path(f).read_bytes())
 w,p,h,g=map(read,(field,polar,phase,guard));a=res;r=[F(*v) for v in w['radial']];v=w['jets'];M=len(v[0][0])-1
 G=F(int(g['gradient_upper_scaled']),int(g['scale']))
 # Uniform b>=.99, l^3>=.98, sqrt(E)<=1.003 and |1-l|<=G^2 hold for these fields.
 assert G<F(95,1000) and F(1)-2*G**2>F(99,100)**2 and (1-G**2)**3>F(98,100)**2 and F(g['maximum_E'])<F(1003,1000)**2
 turn=sum(abs(F(c)) for c in h['phase']['cos']+h['phase']['sin'])+abs(F(h['phase']['constant']))
 # An elementary global bound on |phi - (theta + pi/2)| from the identity c=zr*(zrtheta-tau)/(r*b*l^3).
 for i,(t,T) in enumerate(zip(r,r[1:])):
  dh=T-t;ss=0
  for k in range(1,M+1):
   z,d,vv=[F(x[k]) for x in v[i]];Z,D,V=[F(x[k]) for x in v[i+1]];bb=dh*d;cc=dh**2*vv/2;df=Z-z-bb-cc;ds=dh*D-bb-2*cc;da=dh**2*V-2*cc
   coeff=[z,bb,cc,10*df-4*ds+da/2,-15*df+7*ds-da,6*df-3*ds+da/2]
   ss+=2*k*sum(j*abs(y) for j,y in enumerate(coeff))
  turn+=G*(ss+dh*G)/t/F(99,100)/F(98,100)
 # Bound the two columns of DPxy-I, relative to the Euclidean polar orthonormal frame.
 # If b<=1.003 and b>=.99 then |b-1|<=.01. Also |a|<=G²/l<=G²/.99.
 delta=F(int(g['spectral_upper_scaled']),3*int(g['scale']))+F(a['root_position_ceil_at_1e24'],10**24)/r[0]+F(1003,1000)*F(a['root_turn_ceil_at_1e24'],10**24)
 column1=G**2/F(99,100)+F(1,100)+turn;column2=G*G+turn+delta
 # For the center, bound the Cartesian polynomial first derivatives coefficientwise. The
 # additive term from the sewn-band correction follows its independent one-sided Gram proof.
 t=r[0];D=0
 for axis in range(2):
  for coord in range(2):
   val={}
   for i,j,c in p[axis]:
    n=(i,j)[coord]
    if n==0:continue
    key=(i-(coord==0),j-(coord==1));val[key]=val.get(key,0)+F(c)*n*t**sum(key)
   if axis==coord:val[(0,0)]=val.get((0,0),0)-1
   D+=sum(abs(z) for z in val.values())
 # Separate rounded certificate for the sewn addition. sqrt(1+e)>1 in its Gram bound.
 D+=F(a['upper_ceil_at_1e20'],2*10**20)
 return dict(frame_angle_upper_1e18=up(turn),annulus_DP_minus_I_upper_1e18=up(column1+column2),disk_DP_minus_I_upper_1e18=up(D),gradient_upper=float(G),annulus=float(column1+column2),disk=float(D))

if __name__=='__main__':
 field,phase,terms,raw,guard,out=sys.argv[1:]
 a=main(field,phase,terms,raw);g=graph(field,terms,phase,a,guard);c=json.loads(Path(guard).read_bytes());assert c['field']==hashlib.sha256(Path(field).read_bytes()).hexdigest()
 de=F(int(c['spectral_upper_scaled']),3*int(c['scale']))+F(a['root_position_ceil_at_1e24'],10**24)/F(9,500)+F(1003,1000)*F(a['root_turn_ceil_at_1e24'],10**24)
 g['annular_spectral_upper_at_1e20']=ceil(10**20*(3*de+de*de));g['whole_cap_spectral_upper_at_1e20']=max(g['annular_spectral_upper_at_1e20'],a['upper_ceil_at_1e20'])
 if g['whole_cap_spectral_upper_at_1e20']>=10**14:raise ValueError('Whole cap one-ppm Gram bound unresolved')
 if g['annulus_DP_minus_I_upper_1e18']>=10**18 or g['disk_DP_minus_I_upper_1e18']>=10**18:raise ValueError('Horizontal graph univalence unresolved')
 Path(out).write_text(json.dumps({'seam':a,'global':g,'continuous_guard':hashlib.sha256(Path(guard).read_bytes()).hexdigest()},separators=(',',':'))+'\n')
