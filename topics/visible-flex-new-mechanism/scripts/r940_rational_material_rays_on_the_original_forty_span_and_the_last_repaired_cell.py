"""Fit contact rays on the high cells and turn their intersection
into an exact rational dual on the real physical metric inputs."""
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


def angular(j,r):
    h=Poly([A(2*j+1)/2,one/2])
    def spline(x):
        if x[0]<0:x=-x
        if x[0]<1:return Poly([A(2)/3])-x*x+(x**3)*(one/2)
        if x[0]<2:return (Poly([A(2)])-x)**3*(one/6)
        return Poly([zero])
    return sum((spline(h-Poly([A(i)]))*(one if r==0 else A(i-ctr)/150)
                for i in range(ctr-width,ctr+width+1)),Poly([zero]))

def radial(k,r):
    p=Poly([mesh[k],mesh[k+1]-mesh[k]])
    p=profile(k,r,p)
    return [sum((p[l] if l<len(p) else zero)*A(c.comb(i,l))/c.comb(5,l)
                for l in range(i+1)) for i in range(6)]

def profile(k,r,p):
    if ka<=k<kb:return (p-Poly([center]))*A('2.25') if r==0 else Poly([one])
    if k<ka:
        d=mesh[kl]-mesh[ka]
        y=(p-Poly([mesh[ka]]))*(one/d);v=mesh[ka]-center
    else:
        d=mesh[kr]-mesh[kb]
        y=(p-Poly([mesh[kb]]))*(one/d);v=mesh[kb]-center
    h=Poly([one])-10*y**3+15*y**4-6*y**5
    return (h*v+(y-6*y**3+8*y**4-3*y**5)*d)*A('2.25') if r==0 else h

def field(j,k,side):
    hs=[]
    for r in range(2):
        h=angular(j,r)
        if side:h=Poly([h[n]*(-1)**n for n in range(len(h))])
        hs.append([h*p for p in radial(k,r)])
    return hs

def modified(raw,k,j):
    T,aff,cub,B=curves(raw,k,j)
    if not kl<=k<kr:return T,aff,cub,B
    side=int(j>=120)
    i=239-j if side else j
    if not left<=i<right:return T,aff,cub,B
    h=field(i,k,side)
    for (sgn,t),x in zip(knots,X):
        if sgn!=side:continue
        assert 1<=t<=70
        for axis in range(3):
            a,b=[A(int(p))/10000000000 for p in x[:,axis]]
            if a==0 and b==0:continue
            Y=[v*a+w*b for v,w in zip(*h)]
            B[t][axis]=c.zipadd(B[t][axis],Y)
            if t<=43:aff[t][axis]=c.zipadd(aff[t][axis],Y)
            for link in (t-1,t):
                if link<43:continue
                for v in range(4):
                    z=A(v if link==t-1 else 3-v)/3
                    E=cub[link-43][v]
                    E[axis]=c.zipadd(E[axis],[f*z for f in Y])
    return T,aff,cub,B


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
 for p in range(0,len(u),42):
  Y,B=sample_rows(Z,u[p:p+42],v[p:p+42],S)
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
 m.curves=modified if j==59 else curves
 a=panel(j);b=panel(239-j)
 Z=prepare_base(a,b,j,76)
 u,v=np.meshgrid(np.linspace(-1.,1.,31),np.linspace(.09,.81,73))
 ans=hit(Z,u.ravel(),v.ravel(),32)
 assert ans
 for du,dv,S in [(.13,.019,64),(.025,.004,120),(.004,.0008,200)]:
  u,v=np.meshgrid(np.clip(ans[1]+np.linspace(-du,du,13),-1.,1.),
      np.clip(ans[2]+np.linspace(-dv,dv,13),0.,1.))
  cand=hit(Z,u.ravel(),v.ravel(),S)
  if cand[0]>ans[0]:ans=cand
 result=check(m.raw(a,b,j,76),ans)
 report("PRICE",j=j,**result,elapsed=time.monotonic()-start)
 return j,result

def main():
 global mesh,knots,X,left,right,ctr,width,kl,ka,kb,kr,center
 install()
 d.initialize(sys.argv[4])
 mesh=c.cfg["mesh"]
 ctr,width,kl,ka,kb,kr=55,4,73,76,77,79
 left,right=ctr-width-2,ctr+width+2
 center=A('.275425')
 knots,X=zip(*json.loads(Path('chosen-55.json').read_text()))
 X=np.asarray(X,dtype='int64')
 assert len(X)==len(set(tuple(u) for u in knots)) and X.shape[1:]==(2,3)
 with mp.get_context("fork").Pool(4) as pool:
  out=pool.map(worker,[109,110,111,59])
 raw=json.dumps(out,sort_keys=True).encode()
 Path('true-contacts.json').write_bytes(raw)
 report('DONE',count=len(out),sha256=hashlib.sha256(raw).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()
