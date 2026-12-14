"""Test actual directional prices on x=49,61,71, the angular boundaries
of the previous paired regions. Both incident corrections vanish there."""
import r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds as d
from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import (
 m,s,g,c,q,sys,Path,A,one,zero,panel,curves,Counter,report,json,hashlib,np,mp,time,start)
Poly=m.Poly
def prepare_base(a,b,j,k):
    # Store the full sampled time history of physical differentiations in the
    # exact coordinates used by the certified full-tensor verifier.
    coefficients=m.raw(a,b,j,k)
    z=np.zeros((len(coefficients),22),dtype=np.float64)
    for i,p in enumerate(coefficients):
        for n in range(min(22,len(p))):
            z[i,n]=float(p[n].mid())
    return z.reshape(313,2,3,6,22)

def bernweights(n,t):
    return np.array([c.comb(n,i)*t**i*(1.-t)**(n-i) for i in range(n+1)]).T

def sample_rows(Z,u,v,steps):
    # Z shape (time controls, two columns, Cartesian rows, radial controls, powers)
    basis=(bernweights(5,v)[:,:,None]*(u[:,None,None]**np.arange(22)[None,None,:])).reshape(len(u),-1)
    W=(basis@Z.reshape(-1,132).T).reshape(len(u),313,2,3)
    affine=W[:,1:89].reshape(len(u),2,44,2,3)
    cubic=W[:,89:].reshape(len(u),2,28,4,2,3)
    t=np.arange(steps)/steps
    A=affine[:,:,:-1,None,:,:]*(1.-t[None,None,None,:,None,None])+affine[:,:,1:,None,:,:]*t[None,None,None,:,None,None]
    B=np.einsum('qj,mhrjvc->mhrqvc',bernweights(3,t),cubic)
    return np.concatenate([A.reshape(len(u),2,-1,2,3),B.reshape(len(u),2,-1,2,3),
                           cubic[:,:,-1:,-1]],axis=2),W[:,0]


def install():
    global activate,witness
    import subprocess,ctypes,scipy.sparse as sp
    from itertools import combinations
    from scipy.optimize import linprog
    src=Path("witnesses/topics/visible-flex-new-mechanism/scripts")
    a=(src/"r940_free_common_metric_envelope_over_142_real_links_and_symmetric_mirrors.py").read_text()
    b=(src/"r940_matching_chords_as_coupled_physical_displacement_rows_for_every_real_link.py").read_text()
    ns=dict(np=np,ctypes=ctypes,subprocess=subprocess,combinations=combinations,Path=Path)
    exec(a[a.index("code=r"):a.index("def kernel()")]+b[b.index("def kernel()"):b.index("def rows(")],ns)
    activate=ns["kernel"]()

    witness=ns['witness']


from fractions import Fraction as Rat

def hit(Z,u,v,S):
 best=None
 for p in range(0,len(u),14):
  Y,B=sample_rows(Z,u[p:p+14],v[p:p+14],S)
  H=np.linalg.inv(np.linalg.cholesky(B@B.transpose(0,2,1)))
  F=H[:,None,None]@Y
  G=F@F.swapaxes(-1,-2)
  r=G[...,0,0]-1.;s=G[...,1,1]-1.;m=len(Y)
  V=np.ascontiguousarray(np.stack([.5*(r+s),.5*(r-s),G[...,0,1]],axis=-1).reshape(m,-1,3)*1.e6)
  out=np.zeros((m,5))
  activate(V.ctypes.data,m,V.shape[1],70.,out.ctypes.data)
  for i in np.argsort(-out[:,2])[:3]:
   if out[i,2]<70.:continue
   if best and out[i,2]<best[0]-.02:continue
   cc,times,rays,w=witness(V[[i]],out[[i]])
   value=float(cc[0])*1.e6
   if best and value<best[0]:continue
   rows=[]
   for t,z,a in zip(times[0],rays[0],w[0]):
    if not a:continue
    theta=.5*np.arctan2(z[1],z[0])
    dir=H[i].T@np.array([np.cos(theta),np.sin(theta)])
    e,f=map(int,np.rint(dir*1.e10))
    side,k=divmod(int(t),71*S+1)
    rows.append((side,k,e,f))
   best=(value,float(u[p+i]),float(v[p+i]),S,rows)
 return best

def ray(raw,z,w,S,q):
 side,t,x,y=q
 j,k=divmod(t,S)
 if j<43:
  offset=1+44*side+j;deg=1
 else:
  if j==71:j=70;k=S
  offset=89+112*side+4*(j-43);deg=3
 h=A(k)/S
 M=[]
 for d in range(deg+1):
  p=(offset+d)*36
  m=[]
  for i in range(6):
   m.append(sum(c.comb(5,l)*w**l*(one-w)**(5-l)*raw[p+i*6+l](z) for l in range(6)))
  M.append(m)
 V=[sum(c.comb(deg,d)*h**d*(one-h)**(deg-d)*M[d][i] for d in range(deg+1)) for i in range(6)]
 return sum((x*V[i]+y*V[i+3])**2 for i in range(3))/(x*x+y*y)
def check(raw,ans):
 score,z0,w0,S,directions=ans
 a=int(round(z0*10**8));b=int(round(w0*10**8))
 z=A(a)/10**8;w=A(b)/10**8
 assert abs(a)<=10**8 and 0<=b<=10**8
 prices=[ray(raw,z,w,S,d) for d in directions]
 if len(directions)==2:
  assert directions[0][2:]==directions[1][2:]
  h=l=Rat(0)
  P,Q=prices
 else:
  assert len(directions)==4
  X=[(Rat(x*x,x*x+y*y),Rat(x*y,x*x+y*y)) for _,_,x,y in directions]
  sub=lambda a,b:(a[0]-b[0],a[1]-b[1])
  cross=lambda a,b:a[0]*b[1]-a[1]*b[0]
  U=sub(X[1],X[0]);V=sub(X[3],X[2]);C=sub(X[2],X[0])
  h=cross(C,V)/cross(U,V);l=cross(C,U)/cross(U,V)
  assert 0<h<1 and 0<l<1
  assert all(X[0][i]+h*U[i]==X[2][i]+l*V[i] for i in (0,1))
  lift=lambda r:A(r.numerator)/r.denominator
  P=prices[0]+lift(h)*(prices[1]-prices[0])
  Q=prices[2]+lift(l)*(prices[3]-prices[2])
 assert P>Q>0
 v=(P-Q)/(P+Q)*1000000
 lower=int(np.floor(float(v.lower())*1.e7))-1
 upper=int(np.ceil(float(v.upper())*1.e7))+1
 assert v>A(lower)/10**7 and v<A(upper)/10**7
 return dict(z=a,w=b,steps=S,rays=directions,lower=lower,upper=upper,h=float(h),l=float(l))

def worker(j):
 m.curves=curves
 a=panel(j);b=panel(239-j)
 Z=prepare_base(a,b,j,76)
 v=np.linspace(0.,1.,321)
 ans=hit(Z,-np.ones_like(v),v,32)
 if ans is None:return j,None
 for dv,S in [(.004,64),(.0005,120),(.00004,200),(.000004,320)]:
  v=np.clip(ans[2]+np.linspace(-dv,dv,21),0.,1.)
  cand=hit(Z,-np.ones_like(v),v,S)
  if cand and cand[0]>ans[0]:ans=cand
 assert ans[1]==-1.
 result=check(m.raw(a,b,j,76),ans)
 report("PRICE",j=j,**result,elapsed=time.monotonic()-start)
 return j,result

def main():
 install()
 d.initialize(sys.argv[4])
 with mp.get_context("fork").Pool(3) as pool:
  out=pool.map(worker,[49,61,71])
 raw=json.dumps(out,sort_keys=True).encode()
 Path('true-contacts.json').write_bytes(raw)
 report('DONE',count=len(out),sha256=hashlib.sha256(raw).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()