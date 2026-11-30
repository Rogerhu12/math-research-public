"""Actual full-period material positions connecting the two exactly same-metric waist endpoints."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.linalg import cho_factor,cho_solve

def mod(name):
    sp=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m

H=mod('3f95_short_waist_held_positions');M=mod('3f95_short_capsule_nonround_positions')
def mult(v,a):return v*a[...,None]
def fs(x,m):
    k=np.arange(1,m+1);return np.column_stack([np.ones(len(x)),np.cos(x[:,None]*k),np.sin(x[:,None]*k)])

class Arc:
    def __init__(self,f):
        self.f=f;self.nodes,self.weights=np.polynomial.legendre.leggauss(32)
        self.x=np.unique(np.r_[np.linspace(0,1,17),f.width,1-f.width])
        self.prefix=[]
        for j in range(6):
            a=self.x[:-1];b=self.x[1:];dx=(b-a)/2
            val=dx*(self.speed(j,a[:,None]+dx[:,None]*(1+self.nodes))@self.weights)
            self.prefix.append(np.r_[0,np.cumsum(val)])
        self.edges=np.r_[0,np.cumsum([p[-1] for p in self.prefix])]
    def speed(self,j,t):
        f=self.f
        if j in (1,4):return np.full_like(t,f.flat)
        outer=j in (0,5);b=f.bs[int(not outer)];x=t if j in (2,5) else 1-t
        r,rv,rvv,F,Fp,Fpp=H.terms(x,b,1 if outer else -1,f.rf if outer else 1,f.width)
        return np.hypot(rv,H.C*Fp)
    def length(self,j,t):
        a=np.clip(np.searchsorted(self.x,t,side='right')-1,0,len(self.x)-2)
        l=self.x[a];dx=(t-l)/2
        return self.edges[j]+self.prefix[j][a]+dx*(self.speed(j,l[:,None]+dx[:,None]*(1+self.nodes))@self.weights)

class Geometry:
    def __init__(self,F,arc,eps,nrad,nang,ns,nu,off):
        self.f=F;self.arc=arc;self.eps=eps;self.nr=nrad;self.na=nang
        h=1.3e-5
        self.base=[];self.At=[];self.As=[];self.B=[];self.labels=[]
        u=2*np.pi*(np.arange(nu)+off)/nu
        for j in range(6):
            nj=max(4,ns//4) if j in (1,4) else ns
            t=(np.arange(nj)+off)/nj
            def both(t,u):
                P,C=F.chart(j,t,u,0,0)
                _,S=F.chart(j,t,u,0,np.pi/2)
                rb=fs(2*np.pi*arc.length(j,t)/arc.edges[-1],nrad);ub=fs(u,nang)
                b=np.einsum('ij,kl->ikjl',rb,ub).reshape(len(t),len(u),-1)
                if j==1:
                    rr=F.rf-F.flat*t;ang=np.pi/(2*H.N);xy=rr[:,None]*np.exp(1j*u)
                    p=F.rm*np.exp(1j*ang)
                    # Broad quintic shape cutoff makes every permitted perturbation zero, with two jets, across the true patches.
                    x=np.clip((np.minimum(abs(xy-p),abs(xy+p))/F.flat-.135)/.325,0,1)
                    b*=((x**3)*(10-15*x+6*x*x))[...,None]
                return np.concatenate([P,C,S,b],axis=-1)
            cen=both(t,u);tp=both(t+h,u);tm=both(t-h,u);up=both(t,u+h);um=both(t,u-h)
            cross=(both(t+h,u+h)-both(t+h,u-h)-both(t-h,u+h)+both(t-h,u-h))/(4*h*h)
            jets=[cen,(tp-tm)/(2*h),(up-um)/(2*h),(tp+tm-2*cen)/(h*h),cross,(up+um-2*cen)/(h*h)]
            for k,out in [(0,self.base),(3,self.At),(6,self.As),(9,self.B)]:
                out.append([v[...,k:(None if k==9 else k+3)].reshape(nj*nu,-1) for v in jets])
            tt,uu=np.meshgrid(t,u,indexing='ij');self.labels.extend(zip(np.full(tt.size,j),tt.ravel(),uu.ravel()))
        for k in ('base','At','As','B'):
            setattr(self,k,[np.vstack(v) for v in zip(*getattr(self,k),strict=True)])
        self.col=self.B[0].shape[1]
        val=self.base[1];par=self.base[2];v=self.At[1];w=self.At[2]
        dot=self.dot
        self.E=dot(val,val)+eps**2*dot(v,v);self.F=dot(val,par)+eps**2*dot(v,w);self.G=dot(par,par)+eps**2*dot(w,w)
        self.l=1/np.sqrt(self.E);self.m=1/np.sqrt(self.G-self.F**2/self.E);self.b=-self.m*self.F/self.E
    @staticmethod
    def dot(a,b):return np.einsum('ij,ij->i',a,b)
    def eval(self,phase,c,jac=False):
        ang=np.pi*(1-phase)
        j=[P+self.eps*(np.cos(ang)*X+np.sin(ang)*Y)+b@c for P,X,Y,b in zip(self.base,self.At,self.As,self.B,strict=True)]
        pos,v,u,A,B,D=j
        dot=self.dot;vv=mult(v,self.l);uu=mult(v,self.b)+mult(u,self.m)
        e=(dot(vv,vv)-1)/2;f=dot(vv,uu)/np.sqrt(2);g=(dot(uu,uu)-1)/2
        res=np.stack([e,f,g],axis=1);peak=abs(e+g)+np.hypot(e-g,np.sqrt(2)*f)
        N=np.cross(v,u);normal=np.linalg.norm(N,axis=1);N/=normal[:,None]
        E=dot(v,v);F=dot(v,u);G=dot(u,u);hs=dot(A,N);hm=dot(B,N);hu=dot(D,N)
        p0=1/np.sqrt(E);q0=-F*p0/normal;q1=1/(normal*p0)
        a=hs*p0*p0;b=p0*(hs*q0+hm*q1);d=q0*q0*hs+2*q0*q1*hm+q1*q1*hu
        phi=.5*np.arctan2(2*b,a-d);si,co=np.sin(phi),np.cos(phi)
        dirs=[(p0*co+q0*si,q1*si),(-p0*si+q0*co,q1*co)]
        K=np.stack([p*p*hs+2*p*q*hm+q*q*hu for p,q in dirs])
        im=peak.argmax();ik=abs(K).argmax()%len(peak)
        report=dict(peak=float(peak[im]),K=float(abs(K).max()),at=list(map(float,self.labels[im])),K_at=list(map(float,self.labels[ik])),
                    radius_max=float(np.linalg.norm(pos,axis=-1).max()),rho_min=float(np.linalg.norm(pos[:,:2],axis=1).min()))
        if not jac:return report
        B0,s,th,ss,su,tt=self.B
        vr=mult(s,self.l);ur=mult(s,self.b)+mult(th,self.m)
        outer=lambda b,Y:(b[:,:,None]*Y[:,None,:]).reshape(len(b),-1)
        J=np.stack([outer(vr,vv),(outer(vr,uu)+outer(ur,vv))/np.sqrt(2),outer(ur,uu)],axis=1)
        C=[]
        for (p,q),curv in zip(dirs,K,strict=True):
            t=mult(v,p)+mult(u,q);acc=mult(A,p*p)+mult(B,2*p*q)+mult(D,q*q)
            av,bv=dot(acc,v),dot(acc,u);al=(G*av-F*bv)/normal**2;be=(E*bv-F*av)/normal**2
            fac=mult(ss,p*p)+mult(su,2*p*q)+mult(tt,q*q)-mult(s,al)-mult(th,be)
            C.append(outer(fac,N)-outer(mult(s,p)+mult(th,q),mult(t,2*curv)))
        return report,res,J,K,np.stack(C),peak

def run(o):
    f=H.Model(.045,.12,4);arc=Arc(f)
    g=Geometry(f,arc,o.eps,o.radial,o.angle,o.sample,4*o.angle+5,.5)
    v=Geometry(f,arc,o.eps,o.radial,o.angle,2*o.sample+1,8*o.angle+9,.2291)
    zero=np.zeros((g.col,3));prev=zero
    R=np.diag(np.repeat(np.ravel(np.add.outer((1+np.abs(np.r_[0,1+np.arange(o.radial),1+np.arange(o.radial)]))**4,
         (1+abs(np.r_[0,1+np.arange(o.angle),1+np.arange(o.angle)]))**4)),3))
    end=v.eval(0.,zero);opposite=v.eval(1.,zero)
    out=[];o.out.mkdir(parents=True,exist_ok=True)
    print(json.dumps(dict(endpoints=[end,opposite],radius_control=2*end['radius_max'],actual_fixed='g_X+eps²*dYmark.T*dYmark')),flush=True)
    for phase in o.phases:
        c=prev.copy();bare=v.eval(phase,zero)
        if v.eval(phase,c)['peak']>bare['peak'] or v.eval(phase,c)['K']>o.K:c=zero.copy()
        rows=[]
        for step in range(o.steps):
            tr,res,J,K,C,peak=g.eval(phase,c,True);check=v.eval(phase,c)
            weight=1+32*(peak/max(peak.max(),1e-20))**4
            mat=(J*weight[:,None,None]**.5).reshape(-1,c.size);y=(res*weight[:,None]**.5).ravel()
            cur=np.r_[K.ravel(),-K.ravel()];KJ=np.vstack([C.reshape(-1,c.size),-C.reshape(-1,c.size)])
            best=None
            for reg in (.0005,.005,.04):
                Hess=mat.T@mat+reg**2*R+np.eye(c.size)*2e-7
                grad=mat.T@y+reg**2*R@c.ravel()
                d,ncuts,vio=M.cut_direction(Hess,grad,KJ,np.minimum(.32,np.maximum(o.K-.012-cur,.00001)))
                for sc in (1,.6,.35,.2,.1,.05,.025,.0125):
                    test=c+sc*d.reshape(c.shape);a=g.eval(phase,test);b=v.eval(phase,test)
                    if a['peak']>=tr['peak'] or b['peak']>=check['peak'] or max(a['K'],b['K'])>o.K:continue
                    if best is None or b['peak']<best[0]['peak']:best=b,test,dict(scale=sc,reg=reg,active=ncuts,predicted_violation=vio)
                if best:break
            if not best:break
            val,c,det=best;rows.append(dict(**val,**det))
        row=dict(phase=phase,seed=bare,last=v.eval(phase,c),accepted=len(rows),history=rows,coeff=M.basis.array_sha(c))
        out.append(row);prev=c
        np.savez(o.out/f'phase-{phase}.npz',c=c,phase=phase,eps=o.eps,roots=f.bs)
        print(json.dumps({k:v for k,v in row.items() if k!='history'}),flush=True)
    (o.out/'actual.json').write_text(json.dumps(dict(phi='97f2-held-with-marker',eps=o.eps,roots=f.bs,end=[end,opposite],fields=out,
                                                   source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--eps',type=float,default=.0025);p.add_argument('--radial',type=int,default=3)
    p.add_argument('--angle',type=int,default=7);p.add_argument('--sample',type=int,default=10)
    p.add_argument('--steps',type=int,default=6);p.add_argument('--K',type=float,default=2.675)
    p.add_argument('--phases',type=float,nargs='+',default=[.125,.25,.5,.75,.875]);p.add_argument('--out',type=Path,required=True)
    run(p.parse_args())
