"""Enclose all stress integrals at real times 0 and 37.5 of the
original 142-piece motion. The potential comes from a floating fit.
Every coefficient of the chosen potential is then read as an exact
binary rational. Only the subsequent inequalities matter.
"""
from r940_two_physical_times_with_independent_rotated_gradients_and_an_unknown_common_metric import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sample,PairNodes,Pair)
import importlib.util,multiprocessing as mp
from flint import arb as A,arb_mat as Matrix,arb_poly as Poly
spec=importlib.util.spec_from_file_location('certified_poses',sys.argv[3])
c=importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)
one=A(1);zero=A(0);unit=A(0,1)
def fit(cfg,af):
 setup=Files(cfg,af)
 mesh=PairNodes(setup,120)
 D=Domain(setup,setup.sites,480,4)
 Y=sample(D,[0,75])
 obj=Pair(D,Y[0],Y[75],mesh,2)
 x=obj.reduce(5000.)
 report('POTENTIAL',sha256=hashlib.sha256(np.asarray(x,dtype='<f8').tobytes()).hexdigest(),
        elapsed=time.monotonic()-start,**obj.score(x,5000.))
 z=x.reshape(2,len(setup.sites),121,3)
 assert np.isfinite(z).all()
 assert not np.any(z[:,0,:,:2]) and not np.any(z[:,:,0,0])
 assert not np.any(z[:,:,0,2]) and not np.any(z[:,:,-1,1:])
 return z

def initialize(af):
 global scale
 c.cfg=cfg=af
 u=Path(cfg['sources'][1]['input'])
 u.write_bytes(Path('joined.npz').read_bytes())
 p=Path(cfg['sources'][0]['input'])
 assert hashlib.sha256(p.read_bytes()).hexdigest()==cfg['sources'][0]['sha']
 raw=np.load(p,allow_pickle=False)
 V,c.waist_k,K,n=c.bycontrol(cfg,raw)
 cfg['L']=A(str(cfg['length']));C=cfg['C']=A(str(cfg['perimeter_scale']))
 cfg['fine']=sorted(set(cfg['knots']+sum([s['add'] for s in cfg['corrections']],[])))
 cfg['mesh']=[A(str(z)) for z in cfg['fine']]
 cfg['k0']=one;scale=c.exact(raw['x'][0]).exp()
 cfg['R1']=A(str(cfg['R']))/scale
 cfg['eps']=A(str(cfg['limit']));cfg['radius']=A(str(cfg['outer']))/scale
 cfg['top']=max(2*cfg['modes']+1,4*cfg['seam_order'],2*n)
 c.coeff=[c.bernstein(cfg,v[n:],K) for v in V]
 nt=cfg['quadrant'];d=cfg['order']
 assert nt==240 and len(cfg['mesh'])==potential.shape[1]
 cfg['h']=c.pi/(4*nt)
 c.models=[c.angles(zero,v[:n],cfg['top'],2*nt,d,C) for v in V]
 c.layers=c.local_coefficients(cfg,scale)
 c.ports=c.local_coefficients(cfg,scale,1)
 c.shorts=c.local_coefficients(cfg,scale,2)
 c.lines=c.local_coefficients(cfg,scale,3)
 # Keep only vertices 0,37,38 from this correction layer.
 c.lines=(c.lines[0],[c.lines[1][i] for i in (0,37,38)])
 report('PREPARED',elapsed=time.monotonic()-start)

# The factor multiplying the final Taylor power can depend on angle.
# Enclose each whole power integral by splitting its scalar coefficient
# into midpoint and radius before using odd cancellation.
def mean(p,power=0):
 a=zero;r=zero
 for i,t in enumerate(p.coeffs(),power):
  if i%2==0:a+=t.mid()/(i+1)
  r+=t.rad()/(i+1)
 return a+r*unit

def radial(v):return sum(mean(p) for p in v)/len(v)

def gradients(F,k):
 # Both material coordinate factors are constant on this whole cell.
 # Undo the regular division by 1-v that the source makes on its final span.
 s,t=c.cfg['mesh'][k:k+2];rho=one-(s+t)/2
 h=scale/rho
 V=F[6:9]
 if k==len(c.cfg['mesh'])-2:
  V=[c.mulh(z,one-s,one-t) for z in V]
 return [[[p*scale for p in z] for z in F[3:6]],[[p*h for p in z] for z in V]]

def tractions(which,j,k):
 s,t=c.cfg['mesh'][k:k+2];rho=one-(s+t)/2
 w=potential[which,k:k+2,j//2:j//2+2]
 # x is the local angle in [-1,1] on one of the two half panels.
 b=A(1+2*(j%2))/4
 A0=c.cfg['L']*240/c.pi
 A1=-c.cfg['C']*rho/(t-s)
 out=[]
 for axis in range(3):
  x,y,z,u=map(c.exact,w[:,:,axis].ravel())
  # first component p0 + p1 (2*radial-1), second q0 + q1 x
  g=A0*(y-x);h=A0*(u-z)
  d=A1*(z-x);e=A1*(u-y)
  out.append(((g+h)/2,(h-g)/2,d+b*(e-d),(e-d)/4))
 return out

def moment(F,which,j,k):
 U,V=gradients(F,k)
 gram=[radial(c.dots(P,Q)) for P,Q in ((U,U),(U,V),(V,V))]
 tr=tractions(which,j,k)
 pp=sum(a*a+b*b/3+d*d+e*e/3 for a,b,d,e in tr)
 ux=[]
 for row in (U,V):
  p=q=zero
  for z,(g,h,d,e) in zip(row,tr):
   n=len(z)
   for i,f in enumerate(z):
    a=mean(f)/n
    p+=a*(g+h*(A(2*i+1-n)/(n+1)))
    q+=a*d+mean(f,1)*(e/n)
  ux.extend((p,q))
 return gram,[2*ux[0],2*(ux[1]+ux[2]),2*ux[3]],pp

def quadratic(g):
 a,b,c=g
 return [[4*a,4*b,zero],[4*b,4*(a+c),4*b],[zero,4*b,4*c]]

def residual(cost,H,b,x,P):
 # Mean Frobenius square of the residual.
 rr=P+sum(x[i]*(sum(H[i][j]*x[j] for j in range(3))-2*b[i]) for i in range(3))
 return (abs(rr).upper()*cost).sqrt()

def price(F,G,j,k):
 a,b,p=moment(F,0,j,k);d,e,q=moment(G,1,j,k)
 H=quadratic(a);K=quadratic(d)
 E=[(x-y)*z for x,y,z in zip(a,d,[1000000,2000000,1000000])]
 # A constant stress on this cell. The solve only chooses a value.
 R=Matrix([[H[i][l]+K[i][l]+(A(1+(i==1))/5000 if i==l else zero) for l in range(3)] for i in range(3)])
 z=R.solve(Matrix([[x+y+t/5000] for x,y,t in zip(b,e,E)]))
 x=[z[i,0].mid() for i in range(3)]
 # The actual first tensor dominates .999894 times the middle.
 cost=(a[0]+a[2])/A('.999894')
 net=residual(cost,H,b,x,p)+residual(cost,K,e,x,q)
 work=sum(u*v for u,v in zip(x,E))
 # Nuclear norm is at most sqrt(2) times the Frobenius norm.
 mass=cost*(2*(x[0]**2+2*x[1]**2+x[2]**2)).sqrt()
 return work,net,mass

def panel(j):
 ids=c.cfg['ids'][1:]+[18]
 S,T=[c.full_panel(ids.index(i),j) for i in (0,2)]
 L,M=c.panels(j,0,c.ports,2)
 aux=c.panels(j,0,c.shorts,3)
 Z=c.panels(j,0,c.lines,3)
 def field(B,k):return c.jets(B,k,False)[0]
 times=[(i,t) for i,row in enumerate(c.cfg['gridtime']) for t in row[1:]]
 assert len(times)==43
 for k,(s,t) in enumerate(zip(c.cfg['mesh'],c.cfg['mesh'][1:])):
  X=field(S,k);Y=field(T,k);U=field(L,k);V=field(M,k)
  start=c.lincomb(X,Y,field(Z[0],k),zero)
  def anchor(i):
   if i==0:return X
   if i==4:return Y
   return c.combine(X,Y,U,V,field(aux[i-1],k),A(i)/4)
  def vertex(v):
   w,h=times[v-1]
   return c.lincomb(anchor(w),anchor(w+1),field(Z[v-36],k),h)
  # Supports of the post-repairs are at vertices 32 and 41 only.
  first,second=vertex(37),vertex(38)
  half=[[(x+y)*(one/2) for x,y in zip(a,b)] for a,b in zip(first,second)]
  yield [w*(t-s)*c.pi/480 for w in price(start,half,j,k)]

def section(i):
 vals=[zero,zero,zero]
 for j in range(i,240,4):
  for row in panel(j):
   vals=[a+b for a,b in zip(vals,row)]
  if j%48==i:report('PROGRESS',j=j,elapsed=time.monotonic()-start)
 return [str(t) for t in vals]

def main():
 global potential
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 potential=fit(cfg,af)
 initialize(af)
 with mp.get_context('fork').Pool(4) as pool:
  rows=pool.map(section,range(4))
 W,C,M=[sum(A(s) for s in col) for col in zip(*rows)]
 assert M>0 and C>0
 def necessary(Q):
  t=(W-Q*C-Q*Q*M/1000000)/M
  s=(A('1.000106').sqrt()+Q*one/1000000)**2
  return t/(2*s+t/1000000)
 limits=[(Q,str(necessary(Q))) for Q in [0,360,500,600,700,800,900,1000]]
 info=dict(rows=rows,work=str(W),cost=str(C),mass=str(M),limits=limits)
 data=json.dumps(info,sort_keys=True).encode()
 report('INTEGRAL',**info,elapsed=time.monotonic()-start,sha256=hashlib.sha256(data).hexdigest())
 assert necessary(360)>1
if __name__=='__main__':main()
