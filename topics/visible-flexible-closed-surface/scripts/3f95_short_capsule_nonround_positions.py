"""Fixed nonaxisymmetric metric and constrained Cartesian updates on the complete capsule cap."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.linalg import cho_factor,cho_solve

def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    obj=importlib.util.module_from_spec(spec);spec.loader.exec_module(obj);return obj

basis=module('3f95_short_capsule_cap_positions')
source=module('3f95_r262_thick_capsule_jets')

class Sample:
    def __init__(self,body,phase,ns,nu,n,m,offset):
        self.s=np.r_[0,(np.arange(ns)+offset)/ns,1.]
        self.u=(2*np.pi/nu)*(np.arange(nu)+offset)
        self.ss,self.uu=(v.ravel() for v in np.meshgrid(self.s,self.u,indexing='ij'))
        raw=body.jets(1-phase,self.s,self.u);target=body.jets(1.,self.s,self.u)
        self.base=[raw[k].reshape(-1,3) for k in ('P','V','U','A','B','D')]
        self.f=np.broadcast_to(np.sqrt(target['target_G'])[:,None],raw['analytic_shear'].shape).ravel()
        self.w=target['analytic_shear'].ravel()
        r,a=basis.bases(self.s,self.u,n,m)
        self.b=[np.einsum('ik,jl->ijkl',r[i],a[j]).reshape(len(self.ss),-1) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
        self.knum=self.b[0].shape[1]
    def fields(self,c):
        return [q+b@c for b,q in zip(self.b,self.base,strict=True)]
    def info(self,c,jac=False):
        pos,vs,vu,aa,bb,dd=self.fields(c);dot=lambda v,w:np.einsum('ij,ij->i',v,w)
        def mix(v,a):return v*a[:,None]
        V=vs-mix(vu,self.w/self.f);U=mix(vu,1/self.f)
        residual=np.stack([dot(V,V)/2-.5,dot(V,U)/np.sqrt(2),dot(U,U)/2-.5],axis=1)
        ee,ff,gg=residual.T;spec=abs(ee+gg)+np.hypot(ee-gg,np.sqrt(2)*ff)
        Nv=np.cross(vs,vu);area=np.linalg.norm(Nv,axis=1);N=mix(Nv,1/area)
        E,F,G=dot(vs,vs),dot(vs,vu),dot(vu,vu)
        h,j,k=dot(aa,N),dot(bb,N),dot(dd,N)
        p0=1/np.sqrt(E);q0=-F*p0/area;q1=1/(area*p0)
        n11=p0*p0*h;n12=p0*(q0*h+q1*j);n22=q0**2*h+2*q0*q1*j+q1**2*k
        phi=.5*np.arctan2(2*n12,n11-n22)
        sine,cos=np.sin(phi),np.cos(phi)
        dirs=[(p0*cos+q0*sine,q1*sine),(-p0*sine+q0*cos,q1*cos)]
        curv=np.stack([p**2*h+2*p*q*j+q**2*k for p,q in dirs])
        im=spec.argmax();ik=np.unravel_index(np.abs(curv).argmax(),curv.shape)[1]
        out=dict(peak=float(spec[im]),at=[float(self.ss[im]),float(self.uu[im])],
                 K=float(np.abs(curv).max()),K_at=[float(self.ss[ik]),float(self.uu[ik])],
                 rms=float(np.sqrt(np.mean(residual**2))),area_min=float(area.min()),z_min=float(pos[:,2].min()))
        if not jac:return out
        def outer(b,Y):return (b[:,:,None]*Y[:,None,:]).reshape(len(b),-1)
        _,s,u,a,b,d=self.b
        sv=s-u*(self.w/self.f)[:,None];uv=u/self.f[:,None]
        J=np.stack([outer(sv,V),(outer(sv,U)+outer(uv,V))/np.sqrt(2),outer(uv,U)],axis=1)
        rows=[]
        for (p,q),cur in zip(dirs,curv,strict=True):
            t=mix(vs,p)+mix(vu,q)
            accel=mix(aa,p*p)+mix(bb,2*p*q)+mix(dd,q*q)
            av,bv=dot(accel,vs),dot(accel,vu)
            alpha=(G*av-F*bv)/area**2;beta=(E*bv-F*av)/area**2
            rr=a*(p*p)[:,None]+b*(2*p*q)[:,None]+d*(q*q)[:,None]-s*alpha[:,None]-u*beta[:,None]
            vv=s*p[:,None]+u*q[:,None]
            rows.append(outer(rr,N)-outer(vv,mix(t,2*cur)))
        return out,residual,J,curv,np.stack(rows),spec

def cut_direction(H,h,rows,budget):
    chol=cho_factor(H,check_finite=False)
    d0=cho_solve(chol,-h,check_finite=False)
    act=[];d=d0;peak=0.
    for it in range(100):
        violation=rows@d-budget;idx=int(violation.argmax());peak=float(violation[idx])
        if peak<3e-7:break
        if idx in act:break
        act.append(idx)
        for elim in range(len(act)+1):
            A=rows[act];iA=cho_solve(chol,A.T,check_finite=False)
            M=A@iA
            lam=np.linalg.lstsq(M,A@d0-budget[act],rcond=1e-11)[0]
            if lam.min()>=-1e-11:
                d=d0-iA@lam;break
            del act[int(lam.argmin())]
            if not act:d=d0;break
    return d,len(act),peak

def run(opt):
    b=source.UpperShoulder();prev=None;time=0.;records=[];opt.out.mkdir(parents=True,exist_ok=True)
    for phase in opt.phases:
        n,m=opt.n,opt.m
        g=Sample(b,phase,2*n,4*m+3,n,m,.5)
        v=Sample(b,phase,4*n+1,8*m+9,n,m,.239)
        c=prev*phase/time if prev is not None else np.zeros((g.knum,3))
        baseline=v.info(c*0)
        if v.info(c)['K']>opt.K or v.info(c)['peak']>=baseline['peak']:c*=0
        sample=Sample(b,phase,6*n+1,10*m+11,n,m,.7369)
        bare_dense=sample.info(c*0)
        # Constant H2 grid regularizer controls accepted positions between the nonlinear tests.
        B=g.b;R=np.kron(B[3].T@B[3]+2*B[4].T@B[4]+B[5].T@B[5],np.eye(3))
        result=[]
        for step in range(opt.steps):
            tr,res,J,K,C,peak=g.info(c,True);vr=v.info(c);test=sample.info(c)
            if step==0:
                rng=np.random.default_rng(958);d=rng.normal(size=c.shape);d/=np.linalg.norm(d);hh=1e-7
                rp=g.info(c+hh*d,True);rm=g.info(c-hh*d,True)
                err=np.max(abs((rp[1]-rm[1])/(2*hh)-J@d.ravel()))
                kerr=np.max(abs((rp[3]-rm[3])/(2*hh)-C@d.ravel()))
                if err>2e-7 or kerr>1e-4:raise ArithmeticError((err,kerr))
            weight=1+24*(peak/max(peak.max(),1e-30))**4
            A=(J*np.sqrt(weight[:,None,None])).reshape(-1,c.size)
            y=(res*np.sqrt(weight[:,None])).ravel()
            G=np.vstack([C.reshape(-1,c.size),-C.reshape(-1,c.size)])
            kb=np.r_[K.ravel(),-K.ravel()]
            best=None
            for reg in (.003,.012,.045):
                H=A.T@A+reg**2*R+np.eye(c.size)*1e-5
                grad=A.T@y+reg**2*(R@c.ravel())
                d,active,violation=cut_direction(H,grad,G,np.maximum(.00015,np.minimum(opt.K-.012-kb,.25)))
                for scale in (1,.65,.4,.25,.125,.0625):
                    nc=c+scale*d.reshape(c.shape);ntr=g.info(nc);nv=v.info(nc)
                    if max(ntr['K'],nv['K'])>opt.K or ntr['peak']>=tr['peak'] or nv['peak']>=vr['peak']:continue
                    obs=sample.info(nc)
                    if obs['K']>opt.K or obs['peak']>=test['peak']:continue
                    if best is None or obs['peak']<best[0]['peak']:
                        best=obs,nc,dict(reg=reg,scale=scale,active=active,violation=violation)
                if best:break
            if best is None:break
            out,c,info=best;result.append(dict(**out,**info))
        np.savez(opt.out/f'p{phase}.npz',c=c,phase=phase)
        row=dict(phase=phase,base=bare_dense,after=sample.info(c),seam=float(max(abs(v.b[j][np.isin(v.ss,[0.,1.])]).max() for j in range(6))),
                 accepted=len(result),derivative_fd=float(err),curvature_fd=float(kerr),history=result,coef=basis.array_sha(c))
        print(json.dumps({k:v for k,v in row.items() if k!='history'}),flush=True)
        records.append(row);time=phase;prev=c.copy()
    (opt.out/'actual.json').write_text(json.dumps(dict(source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            target='first fundamental form of exact noncircular capsule tau=1; physical sleeve tau=1-phase',phases=records)))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--n',type=int,default=12);p.add_argument('--m',type=int,default=5)
    p.add_argument('--steps',type=int,default=10);p.add_argument('--K',type=float,default=3.407)
    p.add_argument('--phases',nargs='+',type=float,default=[.125,.25,.5,.75,1.])
    p.add_argument('--out',type=Path,required=True)
    run(p.parse_args())
