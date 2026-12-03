"""Change the latitude foliation on one frozen image while retaining its waist and true polar caps."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import least_squares
from bbc97128_weak_cylindrical import CurvedRaw
from bbc97128_arclength_clock import clock

class Foliation:
    def __init__(self,raw,J,K,t,u):
        self.raw,self.t,self.u=raw,np.asarray(t),np.asarray(u);self.J,self.K=J,K
        self.cut=1-raw.endcap.width/raw.l;self.active=self.t<=self.cut
        n=J+3;knot=np.r_[np.zeros(4),self.cut*np.arange(1,J)/J,np.full(4,self.cut)]
        free=[1]+list(range(3,n-3));A=np.eye(n)[:,free];A[2,0]=3
        B=BSpline(knot,A,3);self.B=[np.nan_to_num(B(self.t,i,extrapolate=False)) for i in (0,1)]
        self.D=3*np.diff(A,axis=0)/(knot[4:-1]-knot[1:-4])[:,None]
        self.modes=np.arange(1,K+1)*2.;p=self.u[:,None]*self.modes
        self.C=np.cos(p);self.Cu=-np.sin(p)*self.modes
        self.ncoef=A.shape[1]*K
        k=np.arange(raw.k+1);self.trig=[np.stack([(np.sin if c==1 else np.cos)(self.u[:,None]*k+b*np.pi/2)*k**b for c in range(3)]) for b in (0,1)]
        self.capdata=None
        if not self.active.all():
            t1=self.t[~self.active];self.capdata=[raw.at(t1,self.u,a,b)/raw.l**a for a,b in ((1,0),(0,1),(1,1))]
        n0=max(128,2*len(self.u));low=self.base_target(n0);self.target=self.base_target(2*n0)
        self.reference_quadrature_change=[float(abs(a/b-1).max()) for a,b in zip(low,self.target)]
    def base_target(self,nu):
        r=self.raw;u=np.arange(nu)*2*np.pi/nu;S=r.at(self.t,u,1,0)/r.l;V=r.at(self.t,u,0,1);SV=r.at(self.t,u,1,1)/r.l
        n,m=len(self.t),nu
        _,_,eb,rb=clock(S.reshape(3,-1),V.reshape(3,-1),SV.reshape(3,-1),n,m)
        return eb.reshape(n,m)[:,0,None],rb.reshape(n,m)[:,0,None]
    def constrained(self,z):
        v=z.reshape(-1,self.K);M=np.max(np.sum(abs(self.D@v),axis=1))
        # The derivative of each radial spline has quadratic B-spline Bernstein controls D@v.
        # For every angle and latitude this projection gives d(original t)/d(new t)>0.15.
        return v/np.sqrt(1+(M/.85)**2)
    def fields(self,v):
        dn=self.B[0]@v;ds=self.B[1]@v
        shift=dn@self.C.T;slope=1+ds@self.C.T;du=dn@self.Cu.T;mix=ds@self.Cu.T
        tt=self.t[:,None]+shift;sel=self.active;n,m=len(self.t),len(self.u);r=self.raw
        p=tt[sel].ravel()
        vals=[r.sp(p,i).reshape(sel.sum(),m,3,r.k+1) for i in range(3)]
        def component(i,j):return np.einsum('tuck,cuk->ctu',vals[i],self.trig[j],optimize=True)
        A=component(1,0);U=component(0,1);AA=component(2,0);AU=component(1,1)
        S,V,SV=[np.zeros((3,n,m)) for _ in range(3)]
        S[:,sel]=A*slope[sel]/r.l;V[:,sel]=U+A*du[sel]
        SV[:,sel]=((AU+AA*du[sel])*slope[sel]+A*mix[sel])/r.l
        if self.capdata is not None:
            for a,b in zip((S,V,SV),self.capdata):a[:,~sel]=b
        return S,V,SV
    def components(self,v):
        S,V,SV=self.fields(v);n,m=len(self.t),len(self.u)
        a,b,eb,rb=clock(S.reshape(3,-1),V.reshape(3,-1),SV.reshape(3,-1),n,m)
        a,b,eb,rb=[j.reshape(n,m) for j in (a,b,eb,rb)]
        e0,r0=self.target
        return (a,b,np.zeros_like(a)),((1+a)*eb/e0-1,b*rb/r0*np.sqrt(eb/e0),(rb/r0)**2-1)
    def audit(self,v):
        sets=self.components(v);out={}
        for key,(a,b,c) in zip(('free','same_reference'),sets):
            sp=abs((a+c)/2)+np.hypot((a-c)/2,b);j,k=np.unravel_index(sp.argmax(),sp.shape)
            out[key]=dict(ABC=[float(abs(z).max()) for z in (a,b,c)],spectral=float(sp[j,k]),peak=[float(self.t[j]),float(self.u[k])])
        out['reference_quadrature_change']=self.reference_quadrature_change
        out['uniform_latitude_derivative_lower']=float(1-np.sum(abs(self.D@v),axis=1).max())
        return out

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source');p.add_argument('out')
    p.add_argument('--mode',choices=['free','fixed'],default='free');p.add_argument('--k',type=int,default=4)
    p.add_argument('--j',type=int,default=8);p.add_argument('--steps',type=int,default=35);p.add_argument('--peak',type=float,default=.004)
    p.add_argument('--start');p.add_argument('--work-r',type=int,default=43);p.add_argument('--work-u',type=int,default=64);d=p.parse_args()
    raw=CurvedRaw(d.source);cut=1-raw.endcap.width/raw.l;sha=hashlib.sha256(Path(d.source).read_bytes()).hexdigest()
    if not cut>0 or d.j<5 or d.k<1:raise ValueError('invalid foliation dimensions')
    work=Foliation(raw,d.j,d.k,np.linspace(0,cut,d.work_r),2*np.pi*np.arange(d.work_u)/d.work_u)
    z0=np.zeros(work.ncoef)
    if d.start:
        old=json.loads(Path(d.start).read_text())
        if (old['image_sha256'],old['J'],old['K'])!=(sha,d.j,d.k):raise ValueError('incompatible source or basis')
        z0=np.array(old['parameters'])
    def fun(z):
        comp=work.components(work.constrained(z))[int(d.mode=='fixed')]
        a=np.stack(comp);a*=np.sqrt(1+(a/d.peak)**2)
        return a.ravel()
    q=least_squares(fun,z0,max_nfev=d.steps,ftol=1.e-10,gtol=1.e-10,xtol=1.e-10)
    v=work.constrained(q.x)
    dense=Foliation(raw,d.j,d.k,np.unique(np.r_[np.linspace(0,1,8*raw.j+1),1-np.linspace(0,raw.endcap.width,49)/raw.l]),2*np.pi*np.arange(192)/192)
    out=dict(image_sha256=sha,J=d.j,K=d.k,objective=d.mode,parameters=q.x.tolist(),true_coefficients=v.tolist(),evaluations=q.nfev,
             inherited_exact_waist_squared=str(raw.witness2()),original=dense.audit(np.zeros_like(v)),new=dense.audit(v))
    Path(d.out).write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:x for k,x in out.items() if k not in ('parameters','true_coefficients')}),flush=True)
if __name__=='__main__':main()
