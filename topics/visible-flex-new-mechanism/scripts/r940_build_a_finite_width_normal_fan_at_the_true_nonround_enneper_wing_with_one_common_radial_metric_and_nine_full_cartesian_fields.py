"""Nine genuine outer strips on the larger Enneper wing, with a common radial metric."""
from pathlib import Path
from math import factorial
import json,sys
import numpy as np
from scipy.spatial import cKDTree
from numpy.polynomial import Polynomial
q=.865766
peak=1.4
offset=.4999
reach=.4997
H=2.15
sigma=2.**-20
edges=np.array([-1.024,-.984,-.963,-.850])
gl,gw=np.polynomial.legendre.leggauss(8)
poly=Polynomial([0,0,0,10,-15,6])
def bump(t):return 315/256*(1-t*t)**4
def raw_radii(x,order):
    a,b,c,d=edges
    f=np.full_like(x,q if order==0 else 0.)
    a1=(a<x)&(x<b);a2=(c<x)&(x<d)
    if order==0:f[(b<=x)&(x<=c)]=peak
    f[a1]+=(peak-q)*poly.deriv(order)((x[a1]-a)/(b-a))/(b-a)**order
    f[a2]+=(peak-q)*poly.deriv(order)((d-x[a2])/(d-c))*(-1/(d-c))**order
    return f
def radii(u):
    # The exact degree-eight kernel and source polynomials are integrated separately on each smooth piece.
    u=(u+np.pi)%(2*np.pi)-np.pi
    split=np.sort(np.c_[-np.ones(len(u)),np.clip((edges-u[:,None])/sigma,-1,1),np.ones(len(u))],axis=1)
    mids=(split[:,:-1]+split[:,1:])/2;half=np.diff(split,axis=1)/2
    t=mids[:,:,None]+half[:,:,None]*gl
    z=u[:,None,None]+sigma*t;weights=half[:,:,None]*gw*bump(t);ans=[]
    for j in range(5):
        field=np.sum(weights*raw_radii(z,j),axis=(1,2))
        if j==0:field+=26*sigma
        if j==4:
            lr=60*(peak-q)/(edges[1]-edges[0])**3;rr=60*(peak-q)/(edges[3]-edges[2])**3
            for e,jump in zip(edges,[lr,-lr,-rr,rr]):
                x=(e-u)/sigma;near=abs(x)<1;field[near]+=jump*bump(x[near])/sigma
        ans.append(field/factorial(j))
    return Jet(ans)
class Jet:
    def __init__(self,f):
        self.f=list(f)
    def data(self,i):return self.f[i]*factorial(i)
    def like(self,a):
        if isinstance(a,Jet):return a
        v=a+0*self.f[0];return Jet([v]+[0*v for _ in range(4)])
    def __add__(self,a):return Jet([b+c for b,c in zip(self.f,self.like(a).f)])
    __radd__=__add__
    def __neg__(self):return Jet([-b for b in self.f])
    def __sub__(self,a):return self+-self.like(a)
    def __rsub__(self,a):return self.like(a)+-self
    def __mul__(self,a):
        g=self.like(a).f
        return Jet([sum(self.f[k]*g[i-k] for k in range(i+1)) for i in range(5)])
    __rmul__=__mul__
    def __truediv__(self,a):
        g=self.like(a).f;h=[]
        for i in range(5):h.append((self.f[i]-sum(h[i-k]*g[k] for k in range(1,i+1)))/g[0])
        return Jet(h)
    def __rtruediv__(self,a):return self.like(a)/self
    def sqrt(self):
        h=[np.sqrt(self.f[0])]
        for i in range(1,5):h.append((self.f[i]-sum(h[k]*h[i-k] for k in range(1,i)))/(2*h[0]))
        return Jet(h)
    def deriv(self):
        return Jet([(i+1)*self.f[i+1] for i in range(4)]+[0*self.f[0]])
def trig(j):
    s=[np.sin(j.f[0])];c=[np.cos(j.f[0])]
    for i in range(1,5):
        s.append(sum(k*j.f[k]*c[i-k] for k in range(1,i+1))/i)
        c.append(-sum(k*j.f[k]*s[i-k] for k in range(1,i+1))/i)
    return Jet(s),Jet(c)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def cross(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def data(a,i):return np.stack([v.data(i) for v in a],axis=-1)
def clock(p):
    g=1+p*p;L2=p.deriv()*p.deriv()+p*p
    h=g-2*offset/g
    aa=(g+2*offset/g)/(h*h);bb=(2*g.sqrt()+4*offset/(g*g.sqrt()))/(h*h)
    v=p.deriv().deriv()-p
    bound=aa*(1+v*v+4*p.deriv()*p.deriv()).sqrt()/L2+bb
    x=(p-q)/.2
    y=x*x*x*(10-15*x+6*x*x)
    for j in range(5):y.f[j]=np.where(x.f[0]>=1,1 if j==0 else 0,np.where(x.f[0]>0,y.f[j],0))
    return (.004+.42*y)/(1+bound)
def edge(t,u):
    p=radii(u);a=Jet([u,np.ones_like(u),0*u,0*u,0*u]);s,c=trig(a);s3,c3=trig(3*a+4*t);st,ct=trig(a+2*t)
    _,c2=trig(2*a+2*t);g=1+p*p
    F=[p*c-p*p*p*c3/3,p*s+p*p*p*s3/3,H+p*p*c2]
    N=[-2*p*ct/g,2*p*st/g,(1-p*p)/g];C=[x-offset*n for x,n in zip(F,N)]
    V=[c.deriv() for c in C];speed=dot(V,V).sqrt();T=[v/speed for v in V];E=cross(T,N)
    return F,N,C,E,speed,clock(p)
def fan(t,u,rad):
    F,N,C,E,sc,psi=edge(t,u);output=[];nn=[];physical=[];jac=[]
    for s in rad:
        si,co=trig(s*psi);Q=[co*n+si*e for n,e in zip(N,E)];W=[co*e-si*n for n,e in zip(N,E)]
        Y=[a+offset*b for a,b in zip(C,Q)]
        Yv=[offset*psi*w for w in W]
        j=np.stack([data(Y,0),data(Yv,0),data(Y,1),-offset*data(Q,0)*psi.f[0][:,None]**2,data(Yv,1),data(Y,2)],axis=1)
        k=(data(Q,0)*data(C,2)).sum(1)/(sc.f[0]**2);jac.append(1-offset*k)
        output.append(j);nn.append(data(Q,0));physical.append(np.c_[k/(1-offset*k),np.full_like(k,-1/offset)])
    return np.stack(output),np.stack(nn),np.stack(physical),np.stack(jac),psi.f[0]
def hard(t):
    p,u=np.meshgrid(np.linspace(0,1,23),2*np.pi*(np.arange(271)+.329)/271,indexing='ij')
    p*=radii(u[0]).f[0];a=p*np.exp(1j*u);h=a-np.exp(-4j*t)*np.conjugate(a)**3/3;z=H+np.real(np.exp(2j*t)*a*a)
    n=-2*np.exp(-2j*t)*np.conj(a)/(1+p*p)
    return np.stack([h.real,h.imag,z],axis=-1).reshape(-1,3),np.stack([n.real,n.imag,(1-p*p)/(1+p*p)],axis=-1).reshape(-1,3)
def main(out):
    out.mkdir(exist_ok=True,parents=True)
    u=np.unique(np.r_[np.linspace(-np.pi,np.pi,321,endpoint=False),np.linspace(-1.026,-.848,133),
               (edges[:,None]+sigma*np.array([-1.2,-.823,-.337,0,.243,.72,1.08])).ravel()])
    rad=np.r_[0.,.01,.07,.20,.40,.62,.83,1.];rows=[]
    for i,t in enumerate(np.linspace(0,np.pi/2,9)):
        j,N,k,jac,psi=fan(t,u,rad);P=j[:,:,0].reshape(-1,3);NN=N.reshape(-1,3);p,n=hard(t)
        tree=cKDTree(np.r_[P,p]);gaps=[]
        for s in [-1,1]:
            d,ix=tree.query(P+s*reach*NN);m=d.argmin();gaps.append([float(d[m]-reach),int(m),int(ix[m])])
        frame=j[:,:,1:3];G=frame@frame.swapaxes(-2,-1)
        if i==0:base=G.copy();inv=np.linalg.inv(np.linalg.cholesky(base))
        spec=np.linalg.eigvalsh(inv@G@inv.swapaxes(-2,-1))
        row=dict(t=t,all_metric_error=float(abs(spec-1).max()),radial_metric_error=float(abs(G[:,:,0,0]/base[:,:,0,0]-1).max()),
            minimum_normal_jac=float(jac.min()),curvature_upper=float(abs(k).max()),relative_bearings=[float(psi.min()),float(psi.max())],
            hard_and_self_point_ball_gaps=gaps,weakest_tangent_area=float(np.linalg.norm(np.cross(frame[:,:,0],frame[:,:,1]),axis=-1).min()))
        if not np.all(np.isfinite(j)) or jac.min()<=0:raise ArithmeticError(row)
        print('ACTUAL_WING_START',i,json.dumps(row),flush=True);rows.append(row)
        np.savez_compressed(out/f'physical-wing-annulus-{i}.npz',u=u,rad=rad,jets=j,unit_normals=N,principal_bends=k,normal_jacobian=jac,psi=psi,phase=t)
    (out/'nine-actual-wing-annuli.json').write_text(json.dumps(rows,allow_nan=False))
if __name__=='__main__':main(Path(sys.argv[1]))
