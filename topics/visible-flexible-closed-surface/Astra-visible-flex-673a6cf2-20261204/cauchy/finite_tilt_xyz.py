"""Physical 3D corrections on the whole finite-angle annulus with a curvature budget."""
import argparse
from hashlib import sha256
from pathlib import Path
import numpy as np
from scipy.linalg import solve
from finite_tilt_height import Surface, physical, seed_module


class CartesianGrid:
    def __init__(self,surface,base,spans,modes,nr,nu):
        r,u,E,self.base=physical(surface,base,nr,nu,geometry="jets")
        S=Surface(surface.theta,spans,modes,surface.donor,surface.arch_height)
        self.r=r[:,None];self.E=E
        self.bs=[S.basis(r,nu=d) for d in range(3)]
        self.nrad=self.bs[0].shape[1]
        k=np.arange(modes+1)
        self.az=[]
        for axis in range(3):
            kk=k[1:] if axis==1 else k
            phi=kk*u[:,None]
            self.az.append([kk**d*np.cos(phi+np.pi/2*(d-int(axis==1))) for d in range(3)])
        self.sizes=[self.nrad*len(az[0].T) for az in self.az]
        self.n=sum(self.sizes)
        self.orders=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]

    def jets(self,coeff):
        tables=np.split(coeff,np.cumsum(self.sizes[:-1]))
        tables=[z.reshape(self.nrad,-1) for z in tables]
        return [v+np.stack([(self.bs[d]@t)@az[j].T for t,az in zip(tables,self.az)],axis=-1)
                for (d,j),v in zip(self.orders,self.base)]

    def metrics(self,coef):
        _,a,b,aa,ab,bb=self.jets(coef)
        dot=lambda v,w:np.sum(v*w,axis=-1)
        ee,ff,gg=dot(a,a),dot(a,b),dot(b,b)
        da,dm,db=ee/self.E-1,ff/(np.sqrt(self.E)*self.r),gg/self.r**2-1
        gram=np.stack([da,np.sqrt(2)*dm,db],axis=-1)
        spec=(abs(da+db)+np.hypot(da-db,2*dm))/2
        cv=np.cross(a,b); det=dot(cv,cv);n=cv/np.sqrt(det)[:,:,None]
        l,m,h=dot(n,aa),dot(n,ab),dot(n,bb)
        tr=(gg*l-2*ff*m+ee*h)/det
        cur=(abs(tr)+np.sqrt(np.maximum(tr*tr-4*(l*h-m*m)/det,0.)))/2
        return gram,spec,cur


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--height",type=Path,required=True);p.add_argument("--output",type=Path,required=True)
    p.add_argument("--start",type=Path);p.add_argument("--steps",type=int,default=8)
    p.add_argument("--spans",type=int,default=8);p.add_argument("--modes",type=int,default=6)
    a=p.parse_args();d,_=seed_module();s=Surface(.148,16,10,d,.015)
    h=np.load(a.height)
    grids=[CartesianGrid(s,h,a.spans,a.modes,nr,nu) for nr,nu in [(97,43),(141,57),(241,73),(361,97),(721,129)]]
    fit=grids[0]
    z=np.zeros(fit.n) if a.start is None else np.load(a.start)
    def watch(z):
        return np.array([(sp.max(),k.max()) for _,sp,k in (g.metrics(z) for g in grids)])
    print("height SHA",sha256(h.tobytes()).hexdigest(),"XYZ columns",len(z),flush=True)
    for it in range(a.steps+1):
        obs=watch(z);print(it,"five-grid physical maxima",obs.max(axis=0),flush=True)
        if it==a.steps:break
        gram,spec,k=fit.metrics(z)
        weights=np.broadcast_to((1+(spec/(np.sqrt(np.mean(spec*spec))+1e-10))**2)**.28, k.shape)
        active=(k>1.65)
        f=(gram*weights[:,:,None]).ravel()
        cg=np.zeros((len(f),len(z)));ck=np.zeros((sum(active.ravel()),len(z)))
        eps=2e-7
        for j in range(len(z)):
            c=z.copy();c[j]+=eps
            g1,_,k1=fit.metrics(c)
            cg[:,j]=((g1-gram)*weights[:,:,None]).ravel()/eps
            ck[:,j]=(k1[active]-k[active])/eps
        H=cg.T@cg
        K=ck.T@ck
        target=np.minimum(2.01-k[active],0.)
        accepted=False
        for pen in (.045,.1,.25,.6):
            normal=H+pen**2*K
            normal.flat[::len(z)+1]+=.0025*np.maximum(np.diag(normal),1e-8)
            direction=solve(normal,-cg.T@f+pen**2*ck.T@target,assume_a="pos")
            for step in 2.**(-np.arange(10)):
                c=z+step*direction;now=watch(c)
                if np.all(now[:,0]<obs[:,0]-1e-8) and now[:,1].max()<2.15:
                    z=c;np.save(a.output,c);accepted=True;break
            if accepted:break
        if not accepted:print("no accepted physical step",flush=True);break
    print("final five grids",watch(z).tolist(),"SHA256",sha256(z.tobytes()).hexdigest(),flush=True)
    np.save(a.output,z)


if __name__=="__main__":
    main()
