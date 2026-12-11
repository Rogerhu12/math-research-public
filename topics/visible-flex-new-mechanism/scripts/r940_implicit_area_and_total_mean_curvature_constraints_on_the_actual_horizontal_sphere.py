"""Two global geometric invariants and the exact rank-two derivative of their physical correction."""
from pathlib import Path
import numpy as np
from scipy import sparse as sp
import sys,json,hashlib
import r940_solve_the_common_area_potential_directly_on_the_full_horizontally_convex_moving_sphere as a

class Integrals:
    def __init__(self,cfg,radial=16,angular=64):
        self.cfg=cfg
        kn=np.array(cfg["knots"])
        z,w=np.polynomial.legendre.leggauss(radial)
        y=((kn[:-1,None]+kn[1:,None])/2+np.diff(kn)[:,None]*z/2).ravel()
        wy=(np.diff(kn)[:,None]*w/2).ravel()
        z,w=np.polynomial.legendre.leggauss(angular)
        theta=a.l*(1+z)/2
        wt=w/2
        self.weights=np.outer(wy,wt).ravel()
        _,ops,b=a.support(cfg,0.,y,theta)
        self.R=(ops[0]+ops[5]).tocsr();self.U=ops[1]
        self.p=self.U.shape[1]
        self.base0=np.stack([b[0]+b[5],b[1]])
        del ops,b
        _,ops,b=a.support(cfg,1.,y,theta)
        self.base1=np.stack([b[0]+b[5],b[1]])-self.base0
        del ops,b
        self.zu=np.repeat(cfg["height"]*a.l*np.cos(a.l*y),len(theta))
        self.B=None;self.axes=None
    def value(self,h,t,jac=False):
        b=self.base0+t*self.base1
        rho=self.R@h+b[0];u=self.U@h+b[1]
        if rho.min()<=0:raise ValueError("global positive support")
        w=np.hypot(self.zu,u);beta=np.arctan2(u,self.zu)
        val=np.array([self.weights@(rho*w),self.cfg["height"]+self.weights@(u*beta)])
        if not jac:return val
        J=np.stack([self.R.T@(self.weights*w)+self.U.T@(self.weights*rho*u/w),
             self.U.T@(self.weights*(beta+u*self.zu/(w*w)))])
        return val,J
    def prepare(self,h):
        val,J=self.value(h,0.,True)
        ids=np.arange(0,self.p,self.cfg["modes"]+1)
        best=None
        for i in ids:
            for j in ids:
                if j<=i:continue
                d=float(np.linalg.det(J[:,[i,j]]))
                if best is None or abs(d)>abs(best[0]):best=(d,int(i),int(j))
        d,i,j=best
        if abs(d)<1.e-8:raise ValueError("global correction rank")
        B=np.eye(self.p)[:,[i,j]]
        self.B=B@np.linalg.inv(J@B);self.axes=[i,j]
        a.s.log("GLOBAL_SUPPORT_RANK",axes=self.axes,determinant=d,values=val.tolist())
        return self.B
    def correct(self,h,t,target,start=None,tol=3.e-14):
        B=self.B
        q=np.zeros(2) if start is None else start.copy()
        for step in range(28):
            f,J=self.value(h+B@q,t,True);r=f-target
            if np.max(abs(r))<tol:
                M=J@B
                return h+B@q,q,J,M,r
            M=J@B
            if np.linalg.svd(M,compute_uv=False)[-1]<1.e-8:raise ValueError("singular invariant root")
            d=np.linalg.solve(M,-r);cost=float(r@r)
            ok=False
            for j in range(15):
                z=q+2.**(-j)*d
                try:v=self.value(h+B@z,t)-target
                except ValueError:continue
                if v@v<cost:q=z;ok=True;break
            if not ok:
                if np.max(abs(r))<2.e-12:return h+B@q,q,J,M,r
                raise ValueError("invariant line search")
        raise ValueError("invariant root did not converge")
    def derivative(self,J,M,dh,dtarget):
        return dh+self.B@np.linalg.solve(M,dtarget-J@dh)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    f=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    v=np.load(f,allow_pickle=False);seed=v["seed"];X=v["X"]
    p=(len(cfg["knots"])-2)*(cfg["modes"]+1)
    k=len(cfg["profile_knots"])-1
    d=(len(X)-k)//2
    hs=np.stack([X[k:k+p],X[k+d:k+d+p]])
    o=Integrals(cfg);o.prepare(hs[0])
    vals=np.stack([o.value(h,t) for t,h in zip([0.,1.],hs)])
    target=vals.mean(axis=0)
    fine=Integrals(cfg,28,96)
    rng=np.random.default_rng(129)
    dh=rng.normal(size=p);dh/=np.linalg.norm(dh)
    dv=rng.normal(size=2)/10
    rows=[];actual=[]
    for t in np.arange(9)/8:
        h=(1-t)*hs[0]+t*hs[1]
        z,q,J,M,r=o.correct(h,t,target)
        dz=o.derivative(J,M,dh,dv)
        fd=[]
        for e in [1.e-4,3.e-5,1.e-5]:
            plus=o.correct(h+e*dh,t,target+e*dv,q)[0]
            minus=o.correct(h-e*dh,t,target-e*dv,q)[0]
            fd.append(float(np.linalg.norm((plus-minus)/(2*e)-dz)/np.linalg.norm(dz)))
        err=fine.value(z,t)-target
        actual.append(z)
        rows.append(dict(t=float(t),root=q.tolist(),residual=r.tolist(),independent=err.tolist(),
            least_singular=float(np.linalg.svd(M,compute_uv=False)[-1]),derivative_errors=fd))
    file=out/"implicit-support-fields.npz"
    np.savez_compressed(file,X=X,seed=seed,B=o.B,target=target,physical=np.stack(actual),times=np.arange(9)/8)
    result=dict(target=target.tolist(),old_values=vals.tolist(),axes=o.axes,rows=rows,
       sha=hashlib.sha256(file.read_bytes()).hexdigest())
    (out/"implicit-invariants.json").write_text(json.dumps(result,indent=2))
    a.s.log("IMPLICIT_SUPPORT_INVARIANTS",**result)
if __name__=="__main__":main()
