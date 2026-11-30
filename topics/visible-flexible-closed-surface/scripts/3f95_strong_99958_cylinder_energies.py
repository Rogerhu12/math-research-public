"""Two-rim harmonic/dual energy trials for any sampled cylinder with a diagonal reference metric."""
import hashlib
import importlib.util
import os
from pathlib import Path

for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np
from scipy.linalg import solve_triangular

ROOT=Path(__file__).resolve().parent


def original(name,sha):
    p=ROOT/(name+".py")
    if hashlib.sha256(p.read_bytes()).hexdigest()!=sha:
        raise ValueError(("Unregistered marked-energy source",name))
    spec=importlib.util.spec_from_file_location(name,p)
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


ref=original("3f95_strong_99958_boundary_energies","4d72b51104b7759e32a910baf8aa697a31bbded7d2eae93f4bebed1f071abd1c")
shape=original("3f95_strong_99958_two_rim_shape","b316259a70ab5645dead693dad9a40246c8461b83cb79d1d2c52b7312fca4fce")


class Cylinder:
    """x=int p ds, length=x(right), p=sqrt(e/g), ds are physical radial quadrature weights."""
    def __init__(self,u,ds,p,x,length,modes=shape.DEFAULT_MODES,angular_weights=None):
        self.u,self.ds,self.p,self.x=map(lambda a:np.asarray(a,float),(u,ds,p,x))
        if not len(self.u) or not len(self.ds) or not all(np.isfinite(v).all() for v in (self.u,self.ds,self.p,self.x)):
            raise ValueError("Nonfinite or empty quadrature")
        self.length=float(length)
        self.modes=tuple(modes)
        if (self.p.shape!=self.ds.shape or self.x.shape!=self.ds.shape or self.ds.ndim!=1 or self.u.ndim!=1
            or np.any(self.p<=0) or np.any(self.ds<=0) or np.any(np.diff(self.x)<=0)
            or self.x[0]<0 or self.x[-1]>self.length or self.length<=0 or not self.modes
            or any(int(k)!=k or k<=0 for k in self.modes) or len(set(self.modes))!=len(self.modes)):
            raise ValueError("Invalid reference cylinder quadrature")
        if angular_weights is None:
            nodes=np.sort(np.mod(self.u,2*np.pi))
            steps=np.diff(np.r_[nodes,nodes[0]+2*np.pi])
            if np.max(abs(steps-2*np.pi/len(nodes)))>2e-11:
                raise ValueError("Equal angular weights require a uniform full circle with no repeated endpoint")
            self.au=np.ones(len(self.u))/len(self.u)
        else:
            self.au=np.asarray(angular_weights,float)
            if self.au.shape!=self.u.shape or np.any(self.au<=0) or abs(np.sum(self.au)-1.)>2e-11:
                raise ValueError("Supply normalized positive quadrature on the entire physical circle")
        self.H=ref.reference(self.length,self.modes)
        self.labels=ref.basis(self.x[:1],self.u[:1],self.length,self.modes)[2]

    @classmethod
    def from_frozen(cls,edges,L,target,order=5,angles=769,modes=shape.DEFAULT_MODES):
        """target(t) gives the two literal diagonal entries in physical s=L*t,u."""
        edges=np.asarray(edges,float)
        dt=np.diff(edges)
        if order<2 or angles<1 or edges[0]!=0 or edges[-1]!=1 or np.any(dt<=0) or L<=0:
            raise ValueError("The source radial subdivisions must partition [0,1]")
        r,w=np.polynomial.legendre.leggauss(order)
        r,w=(r+1)/2,w/2
        t=(edges[:-1,None]+dt[:,None]*r).ravel()
        g=np.asarray(target(t),float)
        if g.shape!=(len(t),2) or np.any(g<=0):
            raise ValueError("Need the actual frozen E,G at all radial nodes")
        p=np.sqrt(g[:,0]/g[:,1]).reshape(-1,order)
        ds=L*dt[:,None]*w
        parts=L*dt*(p@w)
        B=np.empty((order,order))
        for j in range(order):
            poly=np.polynomial.Polynomial.fromroots(np.delete(r,j))
            integral=(poly/poly(r[j])).integ()
            B[:,j]=integral(r)-integral(0.)
        x=(np.r_[0.,np.cumsum(parts)[:-1]][:,None]+L*dt[:,None]*(p@B.T)).ravel()
        u=(np.arange(angles)+.371)*2*np.pi/angles
        return cls(u,ds.ravel(),p.ravel(),x,parts.sum(),modes),t

    def matrices(self,E,F,G):
        E,F,G=map(np.asarray,(E,F,G))
        if E.shape!=(len(self.ds),len(self.u)) or E.shape!=F.shape or G.shape!=E.shape:
            raise ValueError("Physical E,F,G have inconsistent cylinder dimensions")
        det=E*G-F*F
        if np.any(det<=0) or np.any(E<=0):
            raise ArithmeticError("The actual physical immersion has a singular metric")
        area=np.sqrt(det)
        H=self.H
        up,dual=np.zeros_like(H),np.zeros_like(H)
        for a in range(0,len(self.x),6):
            s=slice(a,min(a+6,len(self.x)))
            p=self.p[s,None]
            dx=self.ds[s,None]*p*self.au[None,:]
            g1,g2,f=p*G[s]/area[s]-1,E[s]/(p*area[s])-1,-F[s]/area[s]
            hx,hu,_=ref.basis(self.x[s],self.u,self.length,self.modes)
            A,B=hx.reshape(-1,len(H)),hu.reshape(-1,len(H))
            z1,z2,zf=[(dx*y).reshape(-1,1) for y in (g1,g2,f)]
            h=A.T@(zf*B)
            up+=A.T@(z1*A)+B.T@(z2*B)+h+h.T
            dual+=A.T@(z2*A)+B.T@(z1*B)-h-h.T
        U,L=ref.whiten(H,H+up)
        Q,_=ref.whiten(H,H+dual)
        low=np.linalg.inv(Q)
        low=(low+low.T)/2
        return dict(upper=U,dual=Q,lower=low,cholesky=L,labels=self.labels,
                    minimum_bracket_gap=float(np.linalg.eigvalsh(U-low)[0]))

    def probes(self,data,cluster=2e-6):
        tests=shape.witness_vectors(data["upper"],data["lower"],cluster)
        for a in tests:
            v=a["vector"]
            w=v if a["side"]=="upper" else data["lower"]@v
            a["dual_primal_vector"]=w
            a["coefficients"]=solve_triangular(data["cholesky"].T,w,lower=False)
        return tests

    @staticmethod
    def fixed_values(data,tests):
        out=[]
        for a in tests:
            v,w=a["vector"],a["dual_primal_vector"]
            value=(1-v@data["upper"]@v if a["side"]=="upper" else 2*v@w-w@data["dual"]@w-1)
            out.append(value)
        return np.asarray(out)

    def covectors(self,V,U,probe):
        """Yield slice, d/dX_s, d/dX_u of the *signed* obstruction, weights included."""
        V,U=np.asarray(V),np.asarray(U)
        if V.shape!=(len(self.ds),len(self.u),3) or U.shape!=V.shape:
            raise ValueError("Physical Cartesian tangent arrays have inconsistent dimensions")
        for start in range(0,len(self.x),6):
            s=slice(start,min(start+6,len(self.x)))
            hx,hu,_=ref.basis(self.x[s],self.u,self.length,self.modes)
            vx=(hx@probe["coefficients"])[...,None]
            vu=(hu@probe["coefficients"])[...,None]
            if probe["side"]=="upper":
                vx=vx*self.p[s,None,None]
            else:
                vu=vu*self.p[s,None,None]
            pv,pu=shape.variation(V[s],U[s],vx,vu,probe["side"])
            weight=self.ds[s,None,None]*self.au[None,:,None]
            yield s,weight*pv,weight*pu

    def project(self,V,U,tests,factors):
        """Tensor Jacobian factors are (physical radial array, Cartesian angular array)."""
        r1,a0=factors[1,0]
        r0,a1=factors[0,1]
        rows=np.zeros((len(tests),r0.shape[1],a0.shape[2]))
        for k,p in enumerate(tests):
            for s,pv,pu in self.covectors(V,U,p):
                rows[k]+=r1[s].T@np.einsum("tuc,uck->tk",pv,a0,optimize=True)
                rows[k]+=r0[s].T@np.einsum("tuc,uck->tk",pu,a1,optimize=True)
        return rows


def smoke():
    target=lambda t:np.ones((len(t),2))
    mesh,t=Cylinder.from_frozen(np.linspace(0,1,13),1.,target,5,127,(3,6,9))
    u=mesh.u[None,:]
    t=t[:,None]
    c,s=np.cos(3*u),np.sin(3*u)
    rt=.018*np.pi*np.cos(np.pi*t)*c
    ru=-.054*np.sin(np.pi*t)*s
    radius=1+.018*np.sin(np.pi*t)*c
    zt=1+.009*np.pi*np.sin(2*np.pi*t)*np.sin(6*u)
    zu=.054*np.sin(np.pi*t)**2*np.cos(6*u)
    V=np.stack((rt,np.zeros_like(rt),zt),axis=-1)
    U=np.stack((ru,radius,zu),axis=-1)
    dV=np.stack((.07*np.pi*np.cos(2*np.pi*t)*s,np.zeros_like(rt),np.zeros_like(rt)),axis=-1)
    dU=np.stack((.105*np.sin(2*np.pi*t)*c,.035*np.sin(2*np.pi*t)*s,np.zeros_like(rt)),axis=-1)
    def data(v,w):
        return mesh.matrices(np.sum(v*v,axis=-1),np.sum(v*w,axis=-1),np.sum(w*w,axis=-1))
    baseline=data(V,U)
    tests=mesh.probes(baseline)
    h=2e-5
    values=[mesh.fixed_values(data(V+e*dV,U+e*dU),tests) for e in (-h,h)]
    fd=(values[1]-values[0])/(2*h)
    analytic=[]
    for p in tests:
        analytic.append(sum(np.sum(g*dV[i])+np.sum(f*dU[i]) for i,g,f in mesh.covectors(V,U,p)))
    error=float(np.max(abs(fd-analytic)))
    if error>2e-8:
        raise ArithmeticError(("Model-independent true two-sided signed stress fixture differs",error,fd,analytic))
    return dict(mode_count=len(mesh.H),signed_tests=len(tests),finite_difference_error=error,
                primal_dual_gap_floor=baseline["minimum_bracket_gap"])


if __name__=="__main__":
    import json
    print(json.dumps(smoke(),allow_nan=False))
