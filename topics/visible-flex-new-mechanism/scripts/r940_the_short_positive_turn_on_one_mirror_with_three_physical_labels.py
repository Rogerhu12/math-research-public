"""Enclose one curvature reversal and the resulting necessary position
change on a fixed-metric mirror. The central pose uses the first level
and the earlier poses use all three. The meridian is x=0, y positive.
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

def initialize():
 global fields,pi,basis,base,width,R
 pi=A.pi()
 R=A('.298645')
 width=A('.012')
 base=asinh(one/width)
 x=Poly([zero,one]);y=1-x
 basis=[v*(one/6) for v in (y**3,4-6*x*x+3*x**3,4-6*y*y+3*y**3,x**3)]
 path=Path('four-poses.npz')
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='4eab65b6a04e6480dba0492c0d99ab4f77ec4dd591123932fa8247f6e1e82468'
 fields=[]
 C=float(c.cfg['C'].mid());L=float(c.cfg['L'].mid())
 with np.load(path,allow_pickle=False) as f:
  for k,(nr,na,fixed) in enumerate(f['stages']):
   nr=int(nr);na=int(na)
   w=.012;h=np.arcsinh(1./w);nodes=np.linspace(0.,1.,50001)
   # Match the floating grid computation of the frozen stage weights.
   r=np.interp(np.arange(nr+1)/nr,(1.-.42)*nodes+.42/h*np.arcsinh(nodes/w),nodes)
   deriv=(1.-.42)+.42/h*(1./np.hypot(r,w))
   amp=1.7e-6/np.hypot(nr*deriv/L,2.*na/(np.pi*C*np.maximum(1.-r,1./nr)))
   report('WEIGHTS',nr=nr,na=na,sha=hashlib.sha256(amp.astype('<f8').tobytes()).hexdigest())
   data=f['level%d'%k].reshape(3 if fixed else 4,-1)
   rows=[]
   for j,row in enumerate(data):
    z=row[:-3].reshape(nr+1,na+1,3).copy()
    u=row[-3:].copy()
    if j==3:
     z[:,:,1]=z[:,::-1,0].copy()
     z[:,:,2]=z[:,np.minimum(np.arange(na+1),na-np.arange(na+1)),2].copy()
     u[1]=u[0]
    array=[[],[]]
    for axis in [1,2]:
     for i in range(nr+1):
      a=c.exact(z[i,na,axis]);b=c.exact(z[i,na-1,axis]);w=c.exact(amp[i])
      array[axis-1].append(((2*a+b)*w/3,2*(b-a)*w*(2*na/pi)**2))
    rows.append(([1+c.exact(a)/10000000 for a in u[1:]],array))
   fields.append((nr,rows))

def hull(x,y):return x+(y-x)*A(.5,.5)

def change(X,p,t):
 # Axis first. Each entry contains value, v, vv and angular second derivative.
 z=(p/width)
 w=one/(p*p+width*width).sqrt()
 for nr,rows in fields:
  if t>=len(rows):break
  stretch,a=rows[t]
  x=nr*(A('.58')*p+A('.42')/base*asinh(z))
  x1=nr*(A('.58')+A('.42')/base*w)
  x2=-nr*A('.42')/base*p*w**3
  i0=int(float(x.lower()))-1;i1=int(float(x.upper()))+1
  ranges=[]
  for i in range(i0,i1+1):
   if x<i or x>i+1:continue
   assert 1<=i<=nr-4
   D=x-i
   F=[v(D) for v in basis]
   G=[v.derivative()(D)*x1 for v in basis]
   H=[v.derivative().derivative()(D)*x1**2+v.derivative()(D)*x2 for v in basis]
   M=[]
   for axis,coeff in enumerate(a):
    weights=coeff[i-1:i+3]
    M.append([sum((w*coeff[slot] for w,coeff in zip(vec,weights)),zero) for vec,slot in [(F,0),(G,0),(H,0),(F,1)]])
   ranges.append(M)
  assert 1<=len(ranges)<=2
  X=[[stretch[axis]*x0+(hull(ranges[0][axis][r],ranges[-1][axis][r]) if len(ranges)==2 else ranges[0][axis][r])
         for r,x0 in enumerate(row)] for axis,row in enumerate(X)]
 return X

def make(row):
 out=[]
 for axis in (1,2):
  a=polynomial([p(one)*q.scale for p in row[axis]])
  b=polynomial([p.derivative().derivative()(one)*q.scale/c.cfg['h']**2 for p in row[axis]])
  out.append((a,a.derivative(),a.derivative().derivative(),b))
 return out

def evaluate(row,p,k,t,use):
 h=mesh[k+1]-mesh[k]
 v=(p-mesh[k])/h
 X=[[a(v),b(v)/h,g(v)/(h*h),f(v)] for a,b,g,f in row]
 if use:X=change(X,p,t)
 return list(zip(*X))

def get(p,t,use):
 k=next(i for i in range(102) if mesh[i]<=p and p<mesh[i+1])
 return evaluate(at[k][t],p,k,t,use)[0]

def run(use):
 # Lower bound the positive-turn interval on a short subarc.
 a,l,p,r,b=map(A,['.01712','.07223','.07326','.07415','.10979'])
 knots=[a,l,p,r,b]
 sums=[];mins=[];maxs=[]
 for i,(u,v) in enumerate(zip(knots,knots[1:])):
  length=zero
  low=[A(10000)]*2;high=[A(-10000)]*2
  for k,data in at.items():
   left=max(mesh[k],u);right=min(mesh[k+1],v)
   if right<left:continue
   assert left<right
   n=max(8,int(float((right-left).upper())*140000))
   h=(right-left)/n
   for j in range(n):
    y=left+h*(A(j)+A('.5')+A(0,.5))
    _,X,Y,W=evaluate(data[3],y,k,3,use)
    speed=size(X)
    assert speed>A('.1')
    length+=h*speed
    if i in (1,2):
     curv=wedge(X,Y)/speed**3
     raw=wedge(X,W)
     for t,f in enumerate([curv,raw]):
      low[t]=min(low[t],f.lower())
      high[t]=max(high[t],f.upper())
  report('SEGMENT',level=int(use),left=str(u),right=str(v),length=str(length),low=text(low),high=text(high))
  if i in (1,2):mins.append(low);maxs.append(high)
  sums.append(length)
 def tilt(h,d):
  w=h/(2*R)
  m=2*R*w.sin()
  return (m*w.sin()/(d+m*w.cos())).atan()
 lower=-tilt(sums[0],sums[1])-tilt(sums[3],sums[2])
 good=all(f[0]>0 for f in mins) and (all(f[1]>0 for f in mins) or all(f[1]<0 for f in maxs))
 assert sum(sums,zero)<pi*R
 result=[]
 for t in [0,1,2,3]:
  z=[get(y,t,use) for y in (a,p,b)]
  A0=sub(z[1],z[0]);A1=sub(z[2],z[1])
  assert dot(A0,A1)>0
  turn=(wedge(A0,A1)/dot(A0,A1)).atan()
  shift=lower-turn
  cost=min(size(A0).lower(),size(A1).lower())/2*(shift/2).sin()
  report('TURN',index=t,level=int(use),chords=text([size(A0),size(A1)]),turn=str(turn),lower=str(lower),
        price=str(cost),valid=good)
  result.append([text(x) for x in z])
 return result
def main():
 global mesh,at
 ctx.prec=160
 d.initialize(sys.argv[4])
 ctx.prec=max(150,ctx.prec)
 initialize()
 mesh=c.cfg['mesh']
 raw=panel(239)
 at={}
 for k in range(102):
  if mesh[k+1]<A('.01712') or mesh[k]>A('.10979'):continue
  _,aff,cub,_=curves(raw,k,239)
  at[k]=[make(f) for f in [aff[0],aff[30],aff[35],cub[-1][-1]]]
 result=[run(x) for x in [False,True]]
 data=json.dumps(result).encode()
 Path('mirror-triples.json').write_bytes(data)
 report('SAVE',sha=hashlib.sha256(data).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()
