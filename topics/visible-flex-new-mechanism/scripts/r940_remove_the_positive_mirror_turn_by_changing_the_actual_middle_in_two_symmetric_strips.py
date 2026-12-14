"""Change the physical middle on two symmetric meridian strips.
Try compact normal displacements, then enclose the real position,
metric change and curvature on every affected closed cell.
"""
import r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds as d
from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import (
 m,s,g,c,q,sys,Path,A,one,zero,panel,curves,Counter,report,json,hashlib,np,mp,time,start)
from flint import arb_poly as Poly,ctx
from math import comb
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

def choose():
 data=[]
 for k,v in rgrid(lo,hi,280000):
  U,_,V,_,_=evaljets(k,v,one)
  w=wedge(U[1:],V[1:])
  x=wedge(U[1:],N[1:])
  y=wedge(V[1:],N[1:])
  data.append((v,w,x,y))
 info=[]
 for i in range(241,451,5):
  width=A(i)/100000
  pairs=[]
  for v,w,x,y in data:
   a,b,g=profile(v-center,width)
   d=(x*g-y*b)/1000000000
   pairs.append((float(w.upper()),float(d.lower()),float(d.upper())))
  a,b,u=np.array(pairs).T
  scores=np.arange(300,2100,2)
  tops=np.max(a+np.multiply.outer(scores,u),axis=1)
  ids=scores[tops<-.003]
  if len(ids):
   amp=int(ids[0]+2)
   bound=max((w+A(amp)*(x*profile(v-center,width)[2]-y*profile(v-center,width)[1])/1000000000).upper() for v,w,x,y in data)
   if bound<-.002:
    info.append((amp,i,float(bound)))
  if i%25==16:report('TRY',index=i,peak=float(tops.min()),amp=float(scores[tops.argmin()]))
 report('CANDIDATES',count=len(info),ordered=sorted(info)[:5])
 return sorted(info)[0] if info else None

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
 h1=2*dot3(U,P1)+dot3(P1,P1)
 h2=dot3(U,P2)+dot3(W,P1)+dot3(P1,P2)
 h3=2*dot3(W,P2)+dot3(P2,P2)
 # Infinity norm in the frame normalized by the two old speeds.
 cost=max(abs(h1/E).upper(),abs(h3/G).upper())+abs(h2)/(E*G).sqrt()
 gram=cost/(one-abs(F)/(E*G).sqrt())
 A1=plus(U,P1);A2=plus(W,P2)
 normal=cross3(A1,A2)
 normal=times(one/dot3(normal,normal).sqrt(),normal)
 M=dot3(A1,A1);L=dot3(A1,A2);Z=dot3(A2,A2)
 d1=dot3(normal,plus(H,P11));d2=dot3(normal,plus(J,P12));d3=dot3(normal,plus(K,P22))
 b0=max(abs(d1/M).upper(),abs(d3/Z).upper())+abs(d2)/(M*Z).sqrt()
 b1=b0/(one-abs(L)/(M*Z).sqrt())
 assert E>0 and G>0 and M>0 and Z>0 and abs(F)<(E*G).sqrt() and abs(L)<(M*Z).sqrt()
 return [gram*1000000,b1,dot3(P,P).sqrt() if dot3(P,P)>0 else abs(amp*a*f)*dot3(D,D).sqrt()]

def verify(mult):
 diff=[slope*A(mult)/100,zero,zero]
 top=[zero]*3;count=0
 for k,v in rgrid(center-width,center+width,38000):
  for j in range(64):
   y=(A(j)+A('.5')+A(0,.5))/32-1
   gram,b1,move=estimate(k,v,y,diff)
   top=[max(a,b.upper()) for a,b in zip(top,[gram,b1,move])]
   count+=1
 report('BOUND',mult=mult,values=text(top),cells=count,elapsed=time.monotonic()-start)
 return [mult,*text(top)]

def main():
 global mesh,shapes,center,lo,hi,N,slope,width,amp,theta
 ctx.prec=160
 d.initialize(sys.argv[4])
 ctx.prec=max(150,ctx.prec)
 mesh=c.cfg['mesh']
 center=A('.07319');lo=A('.0686');hi=A('.0778')
 raw=panel(239)
 shapes={}
 for k in range(102):
  if mesh[k+1]<lo or mesh[k]>hi:continue
  _,_,cub,_=curves(raw,k,239)
  shapes[k]=jets(k,cub[-1][-1])
 k=next(i for i in shapes if mesh[i]<=center and center<mesh[i+1])
 U,W,H,J,K=evaljets(k,center,one)
 T=times(one/size(U[1:]),U)
 N=[zero,-T[2],T[1]]
 slope=-dot3(K,N)/W[0]
 theta=2*c.cfg['h']
 def rnd(a):return A(int(round(float(a.mid())*1e10)))/10000000000
 N=[rnd(a) for a in N];slope=rnd(slope)
 report('DIRECTION',N=text(N),slope=str(slope),theta=str(theta),W=text(W),curv=str(wedge(U[1:],H[1:])/size(U[1:])**3))
 for i in range(-16,17):
  v=center+A(i)/5000
  k=next(i for i in shapes if mesh[i]<=v and v<mesh[i+1])
  U,_,H,_,_=evaljets(k,v,one)
  report('PROFILE',v=float(v),k=float(wedge(U[1:],H[1:])/size(U[1:])**3))
 best=choose()
 result=[]
 if best:
  A0,n,det=best
  amp=A(A0)/1000000000;width=A(n)/100000
  report('CHOSEN',height=A0,width=n,det=det)
  with mp.get_context('fork').Pool(4) as pool:
   result=list(pool.map(verify,[0,33,67,100]))
 raw=json.dumps([best,result]).encode()
 Path('mirror-solution.json').write_bytes(raw)
 report('SAVE',sha=hashlib.sha256(raw).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()