"""Change the physical middle on two symmetric meridian strips.
Try compact normal displacements, then enclose the real position,
metric change and curvature on every affected closed cell.
"""
import r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds as d
from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import (
 m,s,g,c,q,sys,Path,A,one,zero,panel,curves,Counter,report,json,hashlib,np,mp,time,start)
from flint import arb_poly as Poly,ctx
from math import comb
import r940_check_the_last_three_motion_cells_on_the_common_74_75_ppm_level_at_radius_299 as changed
old=changed.old
import inspect
R=A('.298645')
def dot(p,q):return p[0]*q[0]+p[1]*q[1]
def wedge(p,q):return p[0]*q[1]-p[1]*q[0]
def sub(p,q):return [x-y for x,y in zip(p,q)]
def size(p):return dot(p,p).sqrt()
def text(p):return [str(x) for x in p]
def asinh(x):return (x+(one+x*x).sqrt()).log()
def polynomial(v):
 u=Poly([zero,one])
 return sum((f*comb(5,i)*(u**i)*(1-u)**(5-i) for i,f in enumerate(v)),Poly([zero]))


def cross3(a,b):
 return [a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3)]

def dot3(a,b):return sum((p*q for p,q in zip(a,b)),zero)
def plus(a,b):return [x+y for x,y in zip(a,b)]
def times(k,a):return [k*x for x in a]

def jets(k,cur):
 # Radial power series with angular polynomial coefficients.
 h=mesh[k+1]-mesh[k]
 x=Poly([zero,one])
 B=[comb(5,i)*x**i*(1-x)**(5-i) for i in range(6)]
 out=[]
 for j,m in [(1,0),(0,1),(2,0),(1,1),(0,2)]:
  row=[]
  for axis in range(3):
   z=[p for p in cur[axis]]
   for _ in range(m):z=[p.derivative() for p in z]
   powers=[]
   for l in range(6-j):
    v=sum((p*f[l+j] for p,f in zip(z,B)),Poly([zero]))
    powers.append(v*(q.scale*A(comb(l+j,j)*(2 if j==2 else 1))/h**j/c.cfg['h']**m))
   row.append(powers)
  out.append(row)
 return out

def evaljets(k,v,y):
 u=(v-mesh[k])/(mesh[k+1]-mesh[k])
 return [[Poly([p(y) for p in series])(u) for series in row] for row in shapes[k]]

def profile(x,w):
 if abs(x)>w:return [zero]*3
 u=x/w;t=one-u**2
 Q=[t**4,-8*u*t**3/w,8*t**2*(7*u**2-1)/(w*w)]
 if not abs(x)<w:Q=[union(a,zero) for a in Q]
 return Q

def union(a,b):return (a+b)/2+(a-b)/2*A(0,1)
def rgrid(a,b,n):
 for k in shapes:
  l=max(a,mesh[k]);r=min(b,mesh[k+1])
  if r<l:continue
  assert l<r
  m=max(8,int(float((r-l).upper())*n))
  h=(r-l)/m
  for i in range(m):yield k,l+h*(i+A('.5')+A(0,.5))

def signed():
 top=A(-1);other=A(100);count=0
 for k,v in rgrid(lo,hi,280000):
  U,W,H,J,K=evaljets(k,v,one)
  a,b,g=profile(v-center,width)
  V=plus(U,times(amp*b,N))
  B=plus(H,times(amp*g,N))
  T=plus(K,times(-8*amp*a/(theta*theta),N))
  top=max(top,wedge(V[1:],B[1:]).upper())
  other=min(other,wedge(V[1:],T[1:]).lower())
  count+=1
 report('SIGNS',top=str(top),other=str(other),cells=count)
 return [str(top),str(other)]

def estimate(k,v,y,diff):
 # y is a normalized angular coordinate in panel 239.
 U,W,H,J,K=evaljets(k,v,y)
 phi=(y-1)*c.cfg['h']
 D=plus(N,times(phi,diff))
 a,b,c2=profile(v-center,width)
 f,g,h=profile(phi,theta)
 P=times(amp*a*f,D)
 P1=times(amp*b*f,D)
 P2=plus(times(amp*a*g,D),times(amp*a*f,diff))
 P11=times(amp*c2*f,D)
 P12=plus(times(amp*b*g,D),times(amp*b*f,diff))
 P22=plus(times(amp*a*h,D),times(2*amp*a*g,diff))
 E=dot3(U,U);F=dot3(U,W);G=dot3(W,W)
 alpha=A('.5')+A(0,.5)
 u=dot3(U,D);w=dot3(W,D)
 h1=2*u*(amp*b*f)+alpha*dot3(P1,P1)
 h2=(u*(amp*a*g)+dot3(U,diff)*(amp*a*f)
     +w*(amp*b*f)+alpha*dot3(P1,P2))
 h3=2*(w*(amp*a*g)+dot3(W,diff)*(amp*a*f))+alpha*dot3(P2,P2)
 # Infinity norm in the frame normalized by the two old speeds.
 cost=max(abs(h1/E).upper(),abs(h3/G).upper())+abs(h2)/(E*G).sqrt()
 gram=cost/(one-abs(F)/(E*G).sqrt())
 A1=plus(U,times(alpha,P1));A2=plus(W,times(alpha,P2))
 normal=cross3(A1,A2)
 normal=times(one/dot3(normal,normal).sqrt(),normal)
 M=dot3(A1,A1);L=dot3(A1,A2);Z=dot3(A2,A2)
 d1=dot3(normal,plus(H,times(alpha,P11)));d2=dot3(normal,plus(J,times(alpha,P12)));d3=dot3(normal,plus(K,times(alpha,P22)))
 b0=max(abs(d1/M).upper(),abs(d3/Z).upper())+abs(d2)/(M*Z).sqrt()
 b1=b0/(one-abs(L)/(M*Z).sqrt())
 assert E>0 and G>0 and M>0 and Z>0 and abs(F)<(E*G).sqrt() and abs(L)<(M*Z).sqrt()
 return [gram*1000000,b1,dot3(P,P).sqrt() if dot3(P,P)>0 else abs(amp*a*f)*dot3(D,D).sqrt()]

def verify(mult):
 diff=[slope*A(mult)/100,zero,zero]
 top=[zero]*3;count=0
 for k,v in rgrid(center-width,center+width,88000):
  for j in range(128):
   y=(A(j)+A('.5')+A(0,.5))/64-1
   gram,b1,move=estimate(k,v,y,diff)
   top=[max(a,b.upper()) for a,b in zip(top,[gram,b1,move])]
   count+=1
 report('BOUND',mult=mult,values=text(top),cells=count,elapsed=time.monotonic()-start)
 return [mult,*text(top)]

def main():
 global mesh,shapes,center,lo,hi,N,slope,width,amp,theta
 ctx.prec=160
 v=inspect.getsource(m.verify)
 assert 'depth==3' in v
 exec(v.replace('depth==3','depth==7'),m.__dict__)
 d.initialize(sys.argv[4])
 old.sharpen()
 old.initialize()
 old.components()
 old.needed_original=old.needed
 changed.needed()
 m.curves=old.position
 ctx.prec=max(150,ctx.prec)
 mesh=c.cfg['mesh']
 center=A('.07319');lo=A('.0686');hi=A('.0778')
 raw=panel(239);other=panel(0)
 shapes={}
 for k in range(102):
  if mesh[k+1]<lo or mesh[k]>hi:continue
  _,_,cub,_=curves(raw,k,239)
  shapes[k]=jets(k,cub[-1][-1])
 N=[zero,A('-.9795842459'),A('.2010340898')]
 slope=A('.1916496287')
 theta=2*c.cfg['h']
 amp=A(594)/1000000000;width=A(276)/100000
 best=signed()
 with mp.get_context('fork').Pool(4) as pool:
  result=list(pool.map(verify,[0,33,67,100]))
 checks=[]
 for k in sorted(shapes):
  info=m.raw(other,raw,0,k)
  for level in (65.,70.,72.,73.25,73.7,74.,74.25,74.5,74.75,74.9):
   ok,stats=m.verify(info,level)
   if ok:break
  checks.append([k,level if ok else 1000,stats])
  report('STRIP',k=k,ok=ok,level=level,info=stats)
 raw=json.dumps([best,result,checks]).encode()
 Path('mirror-solution.json').write_bytes(raw)
 report('SAVE',sha=hashlib.sha256(raw).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()