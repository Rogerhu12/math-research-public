"""Refine one frozen rotational metric and its true polar caps on a Cartesian whole sphere."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy import sparse
from bbc97128_world_metric import Bridge
from bbc97128_weak_cylindrical import CurvedModel, CurvedRaw, check
from bbc97128_sparse_free import optimize
from bbc97128_arclength_clock import clock

def primitive(v):
    c=np.fft.rfft(v,axis=0);k=np.arange(len(c));f=np.zeros(len(c),complex);f[1:]=1/(1j*k[1:])
    if len(v)%2==0:f[-1]=0.
    return np.fft.irfft(c*f.reshape((-1,)+(1,)*(v.ndim-1)),n=len(v),axis=0)

def frozen(S,V,SV,target,variations=None):
    # v is the true normalized angle, so X_l at fixed v is S-hV and Y_v=(r/w)V.
    dot=lambda a,b:np.einsum('ij,ij->j',a,b)
    e0,r0=target;E=dot(S,S);F=dot(S,V);G=dot(V,V);w=np.sqrt(G)
    wt=dot(V,SV)/w;r=w.mean();q=wt.mean()/r;I=primitive(w);h=(primitive(wt)-q*I)/w
    e=E-2*h*F+h*h*G;p=(F-h*G)/w;sq=np.sqrt(e0)
    if variations is None:
        return np.stack((e/e0-1,r*p/(r0*sq),np.full_like(w,(r/r0)**2-1)))
    dE,dF,dG,dpr=variations;dw=dG/(2*w[:,None]);dr=dw.mean(0);dwt=(dpr-wt[:,None]*dw)/w[:,None]
    dq=(dwt.mean(0)-q*dr)/r
    dh=(primitive(dwt)-q*primitive(dw)-I[:,None]*dq-h[:,None]*dw)/w[:,None]
    de=dE-2*h[:,None]*dF+h[:,None]**2*dG-2*(F-h*G)[:,None]*dh
    dp=(dF-h[:,None]*dG-G[:,None]*dh-p[:,None]*dw)/w[:,None]
    return np.stack((de/e0,(r*dp+p[:,None]*dr)/(r0*sq),np.broadcast_to((2*r/r0**2)*dr,de.shape)))

class Metric:
    def __init__(self,raw,nu):self.raw=raw;self.u=np.arange(nu)*2*np.pi/nu;self.cache={}
    def at(self,t):
        if t not in self.cache:
            raw=self.raw;u=self.u
            S=raw.at([t],u,1,0)[:,0]/raw.l;V=raw.at([t],u,0,1)[:,0];SV=raw.at([t],u,1,1)[:,0]/raw.l
            _,_,eb,rb=clock(S,V,SV,1,len(u));self.cache[t]=(eb[0],rb[0])
        return self.cache[t]

class FixedBridge(Bridge):
    def build(self,x,jac=False):
        m=self.nu
        other=super().build(x,jac).reshape((-1,m,len(x)) if jac else (-1,m))[2:]
        data,_=self.fields(x);S,V,SV=data[1],data[2],data[4]
        if jac:
            def d(i,vec):return np.column_stack([vec[c,:,None]*self.b[c][i] for c in range(3)])
            change=(d(1,2*S),d(1,V)+d(2,S),d(2,2*V),d(2,SV)+d(4,V))
        else:change=None
        f=frozen(S,V,SV,self.target,change)
        if self.frozen_peak>0:
            v=frozen(S,V,SV,self.target) if jac else f
            q=(v/self.frozen_peak)**2;w=np.sqrt(1+q)
            if jac:f*=((1+2*q)/w)[:,:,None]
            else:f*=w
        all_rows=np.concatenate((f,other),axis=0)
        return all_rows.reshape((-1,len(x)) if jac else -1)

class FixedModel(CurvedModel):
    def __init__(self,*args,reference,**kwargs):self.reference=reference;super().__init__(*args,**kwargs)
    def ring(self,t,settings):
        b,ids=super().ring(t,settings)
        f=FixedBridge();f.__dict__.update(vars(b));f.target=self.reference.at(t)
        return f,ids

def metric_audit(raw,ref,per,nu):
    W=raw.endcap.width
    t=np.unique(np.r_[np.linspace(0,1,per*raw.j+1),1-np.linspace(0,W,49)/raw.l])
    u=np.arange(nu)*2*np.pi/nu;S=raw.at(t,u,1,0)/raw.l;V=raw.at(t,u,0,1);SV=raw.at(t,u,1,1)/raw.l
    M=Metric(ref,2*nu);Mlow=Metric(ref,nu);worst=-1.;comp=np.zeros(3);audit_error=np.zeros(2)
    for j,v in enumerate(t):
        target=np.array(M.at(v));audit_error=np.maximum(audit_error,abs(np.array(Mlow.at(v))/target-1))
        a,b,c=frozen(S[:,j],V[:,j],SV[:,j],target);comp=np.maximum(comp,np.max(abs(np.stack((a,b,c))),axis=1))
        spec=abs((a+c)/2)+np.hypot((a-c)/2,b);i=spec.argmax()
        if spec[i]>worst:worst=float(spec[i]);point=[float(v),float(u[i]),float(a[i]),float(b[i]),float(c[i])]
    return dict(fixed_ABC=comp.tolist(),fixed_spectral=worst,fixed_peak_at=point,reference_grid_change=audit_error.tolist(),target_angles=[nu,2*nu])

def derivative_check():
    u=np.arange(40)*2*np.pi/40
    S=np.stack((1+.08*np.cos(2*u),.1*np.cos(u),.13*np.sin(u)))
    V=np.stack((.22*np.sin(2*u),np.cos(u),np.sin(u)));SV=np.stack((.12*np.sin(2*u),.09*np.cos(u),-.08*np.sin(u)))
    dS=np.stack((.28*np.cos(2*u),-.19*np.cos(u),.1*np.sin(u)))
    dV=np.stack((.16*np.sin(2*u),.13*np.cos(u),.1*np.sin(u)));dSV=np.stack((.1*np.sin(2*u),.14*np.cos(u),-.07*np.sin(u)))
    dot=lambda a,b:np.einsum('ij,ij->j',a,b)[:,None]
    var=(2*dot(S,dS),dot(S,dV)+dot(V,dS),2*dot(V,dV),dot(V,dSV)+dot(SV,dV));q=(1.09,1.02);h=2e-6
    exact=frozen(S,V,SV,q,var)[:,:,0]
    fd=(frozen(S+h*dS,V+h*dV,SV+h*dSV,q)-frozen(S-h*dS,V-h*dV,SV-h*dSV,q))/(2*h)
    err=float(abs(fd-exact).max())
    if err>2.e-7:raise ArithmeticError(f'fixed metric derivative mismatch {err}')
    return err

def same_endpoints(raw,ref):
    if raw.l!=ref.l or raw.rho!=ref.rho or raw.tw!=ref.tw or raw.endcap.description()!=ref.endcap.description():
        raise ValueError('incompatible source gauge, caps or anchor latitude')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode',choices=['solve','audit']);p.add_argument('reference');p.add_argument('source');p.add_argument('out',nargs='?')
    p.add_argument('--k',type=int,default=24);p.add_argument('--j',type=int,default=32);p.add_argument('--steps',type=int,default=70)
    p.add_argument('--amp',type=float,default=.520);p.add_argument('--nu',type=int,default=208);p.add_argument('--per',type=int,default=8)
    p.add_argument('--target-nu',type=int,default=512);p.add_argument('--rt',type=int,default=3)
    p.add_argument('--peak',type=float,default=.004);p.add_argument('--support-weight',type=float,default=1.)
    p.add_argument('--radius-weight',type=float,default=1.);p.add_argument('--mirror-weight',type=float,default=8.)
    p.add_argument('--curve-weight',type=float,default=.6);p.add_argument('--pairs',action='store_true')
    d=p.parse_args();ref=CurvedRaw(d.reference);raw=CurvedRaw(d.source);same_endpoints(raw,ref)
    digest=hashlib.sha256(Path(d.reference).read_bytes()).hexdigest();jac_error=derivative_check()
    if raw.d.get('fixed_metric_reference_sha256',digest)!=digest:raise ValueError('source was frozen to a different metric')
    if d.mode=='solve':
        if d.out is None:raise ValueError('missing output checkpoint')
        cap=ref.endcap
        opts=dict(peak=0.,frozen_peak=d.peak,collar_points=20,stream=True,gauge=0.,arc_fair=0.,cw=d.curve_weight,kr=3.86,
                  support_weight=d.support_weight,support=.254,rb=1.287,rw=d.radius_weight,ball_weight=d.mirror_weight,mirror_ball=.255)
        model=FixedModel(d.k,d.j,ref.l,float(ref.tw),np.pi/2,d.amp,4*d.k,d.rt,opts,cap,reference=Metric(ref,d.target_nu))
        optimize(model,model.initial(raw),d.steps,d.out)
        dat=json.loads(Path(d.out).read_text());dat['fixed_metric_reference_sha256']=digest
        Path(d.out).write_text(json.dumps(dat,separators=(',',':'))+'\n');raw=CurvedRaw(d.out)
    print(json.dumps(dict(reference_sha256=digest,fixed_jacobian_check=jac_error,**metric_audit(raw,ref,d.per,d.nu),
                          geometry=check(d.out if d.mode=='solve' else d.source,d.per,d.nu,d.pairs))),flush=True)
if __name__=='__main__':main()
