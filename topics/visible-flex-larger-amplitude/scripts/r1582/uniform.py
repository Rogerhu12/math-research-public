"""Whole-sphere curvature correction in the antipodally even gauge.
Every candidate uses its parent's physical meridian, scalar coefficients and
amplitude. No shape, phase, original relative Gram or source is refitted.
"""
import json,os
from pathlib import Path
import numpy as np
from scipy.linalg import solve
from changed import word
from cartesian import getparent,basis
from mirror import radial,PI

def qjet(curves,u,q,t,w):
    x=curves[2]
    cs=np.cos(2*q)[None,:];sn=np.sin(2*q)[None,:]
    h=np.stack((t*x(u)[:,None]*cs,t*x(u,1)[:,None]*cs,-2*t*x(u)[:,None]*sn,
                t*x(u,2)[:,None]*cs,-2*t*x(u,1)[:,None]*sn,-4*t*x(u)[:,None]*cs))
    for i,v in enumerate(w):
        k=2*(i//16)
        a,b,d=basis(u,k,i%16,True);cs=np.cos(k*q)[None,:];sn=np.sin(k*q)[None,:]
        h+=v*np.stack((a[:,None]*cs,b[:,None]*cs,-k*a[:,None]*sn,d[:,None]*cs,
                       -k*b[:,None]*sn,-k*k*a[:,None]*cs))
    return h
class Quad:
    def __init__(self,curves,nr,nq,K,deg,shift):
        nodes,weights=np.polynomial.legendre.leggauss(nr)
        self.u=(nodes+1)*PI/4;self.q=2*PI*(np.arange(nq)+shift)/nq
        self.weights=(weights*PI/4)[:,None]*np.full((1,nq),2*PI/nq)
        r,z=curves[:2];u=self.u;q=self.q
        self.curves=curves
        self.r=r(u)[:,None];self.z=z(u)[:,None]
        self.ru=r(u,1)[:,None];self.zu=z(u,1)[:,None]
        self.ruu=r(u,2)[:,None];self.zuu=z(u,2)[:,None]
        R=self.r;Z=self.z;Ru=self.ru;Zu=self.zu
        rr=R*R+Z*Z
        lam=np.arctan2(Z,R)
        lu=(R*Zu-Z*Ru)/rr
        luu=(R*self.zuu-Z*self.ruu-2*lu*(R*Ru+Z*Zu))/rr
        self.B=[]
        for k in range(0,K+1,2):
            cs=np.cos(k*q)[None,:];sn=np.sin(k*q)[None,:]
            for j in range(deg+1):
                f,df,ddf=radial(lam[:,0],k,j)
                A=f[:,None];U=df[:,None]*lu
                UU=ddf[:,None]*lu**2+df[:,None]*luu
                self.B.append(np.stack((A*cs,U*cs,-k*A*sn,UU*cs,-k*U*sn,-k*k*A*cs)))
        self.B=np.stack(self.B,axis=-1)
        self.n=self.B.shape[-1]
    def metric(self,t,w):
        h,hu,hq,huu,huq,hqq=qjet(self.curves,self.u,self.q,t,w)
        r,z,ru,zu,ruu,zuu=self.r,self.z,self.ru,self.zu,self.ruu,self.zuu
        v2=ru**2+zu**2;v=np.sqrt(v2);vu=(ru*ruu+zu*zuu)/v
        P0=(r*zu-z*ru)/v; phi0u=r*ru+z*zu
        c=zu/v; theta=(ru*zuu-zu*ruu)/v**3;kg=c*theta/r
        hss=(huu-hu*vu/v)/v2
        hbb=hqq/r**2+ru*hu/(r*v2);hbs=(huq-ru*hq/r)/(v*r)
        residual=-P0*((c/r)*hss+theta*hbb)+2*kg*(phi0u*hu/v2-h)
        residual+=hss*hbb-hbs**2+kg*(hu**2/v2+hq**2/r**2)
        rs=r*r+z*z+2*h;rho=np.sqrt(np.maximum(0.,rs))
        if np.min(rho)<=0:raise ValueError("nonpositive radius")
        U=(phi0u+hu)/rho;Q=hq/rho
        UU=(v2+r*ruu+z*zuu+huu-U**2)/rho
        UQ=(huq-U*Q)/rho;QQ=(hqq-Q**2)/rho
        P2=rs*(1-U**2/v2-Q**2/r**2)
        if P2.min()<=0:raise ValueError("nonpositive support")
        self.K=1-rs**2/P2**2*residual
        a=(v2-U**2)/rs;b=-U*Q/rs;d=(r**2-Q**2)/rs
        au=(2*v*vu-2*U*UU)/rs-2*a*U/rho
        aq=-2*U*UQ/rs-2*a*Q/rho
        bu=-(UU*Q+U*UQ)/rs-2*b*U/rho
        bq=-(UQ*Q+U*QQ)/rs-2*b*Q/rho
        du=(2*r*ru-2*Q*UQ)/rs-2*d*U/rho
        dq=-2*Q*QQ/rs-2*d*Q/rho
        D=a*d-b*b;J=np.sqrt(D)
        Du=au*d+a*du-2*b*bu;Dq=aq*d+a*dq-2*b*bq
        self.da=self.weights*J
        self.inv=(d/D,-b/D,a/D)
        self.drift=((du-bq-(d*Du-b*Dq)/(2*D))/D,
                    (aq-bu-(a*Dq-b*Du)/(2*D))/D)
        # k0 in this material u coordinate is the exact radial development.
        A0=(P0*v/(r*r+z*z))**2;D0=r*r/(r*r+z*z)
        tr=a/A0+d/D0;det=D/(A0*D0)
        diff=np.sqrt(np.maximum(0,tr*tr-4*det))
        self.lo=2*det/(tr+diff);self.hi=(tr+diff)/2
    def bases(self):
        return [x.reshape(-1,self.n) for x in self.B]
    def fit(self,start):
        f,fu,fq,*_=self.bases()
        w=self.da.ravel()
        aa,bb,dd=self.inv
        A=fu.T@((w*aa.ravel())[:,None]*fu+(w*bb.ravel())[:,None]*fq)
        A+=fq.T@((w*bb.ravel())[:,None]*fu+(w*dd.ravel())[:,None]*fq)
        c=start.copy()
        for i in range(14):
            v=f@c;e=np.exp(np.clip(2*v,-80,80))
            error=f.T@(w*(e-self.K.ravel()))-A@c
            if max(abs(error))<2e-13:break
            D=f.T@((2*w*e)[:,None]*f)-A
            step=np.linalg.lstsq(D,error,rcond=5e-13)[0]
            old=np.linalg.norm(error)
            for scale in (.999,.5,.25,.125,.0625,.03125):
                cc=c-scale*step;new=f.T@(w*(np.exp(np.clip(2*f@cc,-80,80))-self.K.ravel()))-A@cc
                if np.linalg.norm(new)<old:break
            else:break
            c=cc
        return c,i+1,float(np.linalg.norm(error))
    def audit(self,c):
        f,fu,fq,fuu,fuq,fqq=(v@c for v in self.B)
        a,b,d=self.inv;g,h=self.drift
        lap=a*fuu+2*b*fuq+d*fqq+g*fu+h*fq
        newK=np.exp(-2*f)*(self.K-lap);fact=np.exp(2*f)
        aa=float(np.min(fact*self.lo));bb=float(np.max(fact*self.hi))
        eps=float(np.max(abs(newK-1)));lam=6*np.sqrt(aa/bb)/bb
        ans=dict(rawK=float(np.max(abs(self.K-1))),normalized=safe(fact-1),
                  correctedK=eps,a=aa,b=bb,spectralLower=float(lam))
        if lam>2 and newK.min()>0:
            B=.5+np.exp(.5)-1+np.sqrt(2)*np.exp(.5+bb*PI**2/8)/(lam-2)
            if eps<=1/(32*B**2):
                ans["conditionalMetricBound"]=float(np.expm1(2*max(abs(f).ravel())+4*B*eps))
        return ans
def safe(x):return float(np.max(abs(x)))
def main():
    seed=os.environ["SCIENCE_INPUT"]
    p,original=getparent(seed);curves,geo=word(p,16385)
    ans=dict(seed=seed,physical=geo,levels=[])
    for degree,K in ((10,10),(17,16)):
        grid=Quad(curves,76,53,K,degree,.25)
        audits=[Quad(curves,101,67,K,degree,.17),Quad(curves,127,83,K,degree,.62)]
        c=np.zeros(grid.n);rows=[]
        ans["levels"].append(dict(degree=degree,K=K,rows=rows))
        for s in [dict(t=0.,coeff=np.zeros(len(original[0]["coeff"])))]+original:
            try:
                for g in [grid]+audits:g.metric(s["t"],s["coeff"])
                c,it,err=grid.fit(c)
                row=dict(t=s["t"],iterations=it,weakResidual=err,train=grid.audit(c),
                         held=[g.audit(c) for g in audits],coeff=c.tolist())
            except ValueError as e:row=dict(t=s["t"],guard=str(e))
            rows.append(row);Path("uniform.json").write_text(json.dumps(ans,allow_nan=False)+"\n")
            print("UNIFORM_STAGE",seed,degree,s["t"],json.dumps(row.get("held",row.get("guard"))),flush=True)
if __name__=="__main__":main()
