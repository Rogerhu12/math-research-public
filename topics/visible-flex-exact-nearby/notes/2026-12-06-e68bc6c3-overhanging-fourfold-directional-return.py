"""Finite nonlinear fourfold directional return from an entire overhanging cap.
Outputs the two missing low rows, the whole mixed row and the physical Cauchy
errors. The switched positive donor datum is a diagnostic for a thin transition.
"""
import argparse
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import spsolve

p=Path(__file__).with_name("2026-12-06-e68bc6c3-two-real-polar-port-polar-metric-and-image.py")
spec=importlib.util.spec_from_file_location("polar_image",p)
image=importlib.util.module_from_spec(spec);spec.loader.exec_module(image)
pole=image.pole

class DirectionBand(pole.PoleBand):
    def configure(self,kl,orthogonal=False,angle_shift=0.):
        self.kl=kl;n=self.n
        phi=(np.arange(4*n)+.5)*np.pi/(4*n)
        qc=(np.arange(n)+.5)*np.pi/n
        pp=np.arange(1,n)*np.pi/n;j=np.arange(n)
        cos=np.cos(np.outer(phi,j));sin=np.sin(np.outer(phi,j[1:]))
        self.Eq=(2/n)*(cos@np.cos(np.outer(j,qc)))-1/n
        self.Ep=(2/n)*(sin@np.sin(np.outer(j[1:],pp)))
        self.H=(2/len(phi))*np.cos(np.outer(np.arange(2,n+1),phi))
        self.material_cos=np.cos(phi)
        orientation=phi+2*angle_shift*np.sin(phi)
        sign=-1 if orthogonal else 1
        self.cos,self.sin=sign*np.cos(orientation),sign*np.sin(orientation)
        self.mu=(1-self.cos)/2
        self.qtrue=pole.mid.periodic(self.lower["q"],phi)
        self.ptrue=pole.mid.periodic(self.lower["p"],phi)
        self.Dtrue,self.Btrue,_=self.shapes(self.qtrue,self.ptrue)
        self.target=self.H@self.Dtrue

    def shapes(self,q,p):
        s=(p*p+self.kl)/q
        return self.mu*s+(1-self.mu)*q+self.sin*p, -(s-q)*self.sin/2-p*self.cos,s

    def residual(self,x,lam,jac=False):
        outer=super().residual(x,lam,jac)
        r=outer[0] if jac else outer
        n,e=self.n,self.width;g=self.m*e
        q=self.Eq@x[:n];p=self.Ep@x[n:e]
        if min(q)<=0: raise ValueError("rim spectral Q crossed zero")
        d,b,s=self.shapes(q,p)
        r[g:g+n-1]=self.H@d-lam*self.target
        r[g+n-1]=x[-1]
        if not jac:return r
        jq=(self.H*(1-self.mu-self.mu*s/q))@self.Eq
        jp=(self.H*(self.sin+2*self.mu*p/q))@self.Ep
        block=sparse.csr_matrix(np.c_[jq,jp])
        last=sparse.csr_matrix(([1.],([0],[len(x)-1])),shape=(1,len(x)))
        boundary=sparse.hstack([block,sparse.csr_matrix((n-1,len(x)-e))],format="csr")
        return r,sparse.vstack((outer[1][:g],boundary,last,outer[1][g+n:]),format="csc")

    def newton(self,x,lam):
        for iteration in range(19):
            r,J=self.residual(x,lam,True);eta=np.linalg.norm(r,np.inf)
            if eta<2e-10:return x,iteration,eta
            dx=spsolve(J,-r);a=1.
            q=x[:-1].reshape(self.m+1,self.width)[:,:self.n]
            dq=dx[:-1].reshape(self.m+1,self.width)[:,:self.n]
            for old,delta in [(q,dq),(self.Eq@x[:self.n],self.Eq@dx[:self.n])]:
                neg=delta<0
                if np.any(neg):a=min(a,.8*np.min(-old[neg]/delta[neg]))
            while a>1e-7:
                y=x+a*dx
                if np.linalg.norm(self.residual(y,lam),np.inf)<eta*(1-1e-5*a):break
                a*=.5
            else:return None,iteration,eta
            x=y
        return None,iteration,eta

def run(args):
    lower=pole.mid.helper.read_port(args.lower)
    pars=np.array(json.loads(args.controls)) if args.controls else image.BASE
    obj,dat=image.field(lower,pars,args.n,args.nc,args.tail)
    obj.__class__=DirectionBand
    obj.configure(.025,args.orthogonal,args.angle_shift)
    info=obj.solve();n=obj.n;e=obj.width;x=obj.x
    q=obj.Eq@x[:n];p=obj.Ep@x[n:e]
    d,b,s=obj.shapes(q,p);delta=d-obj.Dtrue;db=b-obj.Btrue
    phi=(np.arange(4*n)+.5)*np.pi/(4*n)
    st=dict(achieved=info['achieved'],finiteResidual=info['codazziDiscreteResidual'],
            lowerDQ=[delta.mean(),2*np.mean(delta*np.cos(phi))],
            lowerMixedRms=np.sqrt(np.mean(db**2)),lowerMixedSup=np.max(abs(db)),
            physicalQRms=np.sqrt(np.mean((q-obj.qtrue)**2)),physicalPRms=np.sqrt(np.mean((p-obj.ptrue)**2)),
            modalProjectionError=np.max(abs(obj.H@delta)),resolved=info["achieved"]==1,
            lowerMixedSines=[2*np.mean(db*np.sin(j*phi)) for j in range(1,13)],
            laterPolarRadius=dat["radiusRatio"],sampledShapePeak=info['peakOnRadialCells'])
    if st['resolved']:
        old=np.array(json.loads(Path(args.lower).read_text())['f'])
        st['image']=image.sample_image(obj,x,dat,old,args.witness,args.south)
    return st

if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("lower");ap.add_argument("output")
    ap.add_argument("--n",type=int,default=26);ap.add_argument("--nc",type=int,default=32)
    ap.add_argument("--tail",type=float,default=2.75);ap.add_argument("--controls")
    ap.add_argument("--orthogonal",action="store_true")
    ap.add_argument("--angle-shift",type=float,default=0.)
    ap.add_argument("--south",type=float,default=-.61647427)
    ap.add_argument("--witness",nargs=3,type=float,default=[2.0316201,.0000448,1.2651676])
    a=ap.parse_args();out=run(a)
    Path(a.output).write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps(out))
