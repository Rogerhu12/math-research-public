"""The scalar area potential and its actual covariant Hessian on the complete physical cap."""
from pathlib import Path
import numpy as np
from scipy import sparse as sp
from scipy.interpolate import BSpline,CubicSpline
from scipy.integrate import cumulative_simpson
import json,sys,hashlib
import r940_continuous_time_polar_controls_and_two_spectral_hinges_on_the_moving_analytic_oval as cap
from r940_continuous_time_polar_controls_and_two_spectral_hinges_on_the_moving_analytic_oval import mul,norm,proj,weighted,solve,hits,Rim,Grid,Domain,W,log

def free(kn,drop=3):
    return BSpline(np.r_[[0.]*5,kn,[1.]*5],np.eye(len(kn)+4)[:,3:-drop],5)

class Patch:
    def __init__(self,cfg,t,y,idx,seed):
        self.cfg=cfg;self.rim=Rim(cfg,t)
        self.domain=Domain(self.rim,dict(cfg,initial=t==0),y,idx)
        self.g=self.domain.obj
        self.n=self.g.n
        self.ids=np.r_[0:3,self.g.nu:self.g.total]
        self.fixed=seed.copy()
        self.JD=self.g.jets(seed)[1:]
        self.z=self.rim.C
        self.y=np.repeat(y,len(idx))
        self.spline=free(cfg["profile_knots"],2)
        self.k=self.spline([0.]).shape[1]
        f=free(cfg["potential_knots"],4)
        m=cfg["potential_modes"];a=idx*8./self.rim.n*W
        self.ops=[]
        self.unit=[]
        self.base=[]
        for i,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]:
            A=(2*np.arange(m+1)*W)**i*np.cos(2*np.outer(a,np.arange(m+1))+i*np.pi/2)
            self.ops.append(sp.kron(sp.csr_matrix(f(y,j)),sp.csr_matrix(A),format="csr"))
            u=(-1)**j*cap.parent.piece(1-y,0,j)*(i==0)
            b=(self.z*cfg["scale"]*cap.parent.piece(y,1,j)-cfg["scale"]**2*(-1)**j*cap.parent.piece(1-y,2,j))*(i==0)
            self.unit.append(np.repeat(u,len(idx)));self.base.append(np.repeat(b,len(idx)))
        self.unit=np.stack(self.unit);self.base=np.stack(self.base)
        self.p=len(self.ids);self.q=self.ops[0].shape[1]
    def split(self,x):
        B=x[:self.k+1];fields=x[self.k+1:]
        a=self.fixed.copy();a[self.ids]=fields[:self.p]
        return B,a,fields[self.p:]
    def profile(self,F,coeff,v,d=0):
        C=self.z;K=self.cfg['start_K']
        return (C*C*cap.parent.piece(v,0,d)-2*K*F*F*cap.parent.piece(v,2,d)+
             2*F*(-1)**d*cap.parent.piece(1-v,1,d)+self.spline(v,d)@coeff)
    def evaluate(self,x,jac=False,info=False):
        cfg=self.cfg;n=self.n;k=self.k
        B,a,b=self.split(x);F=B[0];L=cfg["scale"]
        if not 0.25<F<3.4:raise ValueError("potential range")
        raw=self.domain.evaluate(a,jac,info)
        jet=np.stack([O@b for O in self.ops])+self.base+F*self.unit
        z,zx,zy,zxx,zxy,zyy=jet
        v=z/F
        if not 0<v.min() or not v.max()<1 or not zy.min()>0:raise ValueError("potential coordinate")
        Y=self.g.jets(a)[0];_,A,C,D,E,G=Y
        aa=proj(A,A);cc=proj(C,C);ac=proj(A,C);det=aa*cc-ac*ac
        if det.min()<=0:raise ValueError("Gram")
        u=(zx*cc-zy*ac)/det;w=(zy*aa-zx*ac)/det
        dual1=(mul(cc,A)-mul(ac,C))/det[:,None]
        dual2=(mul(aa,C)-mul(ac,A))/det[:,None]
        grad=mul(u,A)+mul(w,C)
        N=np.cross(A,C)/np.sqrt(det[:,None])
        W0=self.profile(F,B[1:],v);W1=self.profile(F,B[1:],v,1)/F
        W2=self.profile(F,B[1:],v,2)/(F*F)
        if W0.min()<=0:raise ValueError("profile")
        J,Q=self.JD
        if info:
            values=[]
            for zz,Z,g,h in [(zxx,D,aa,J*J),(zxy,E,ac,J*Q),(zyy,G,cc,Q*Q)]:
                values.append((zz-proj(grad,Z)-.5*W1*g)/h)
            raw.update(potential_hessian=float(max(np.max(abs(t)) for t in values)),
               potential_norm=float(np.max(abs(proj(grad,grad)-W0))/self.z**2),
               potential_monotone=float(zy.min()),period=float(F))
            return raw
        values=[raw[0] if jac else raw]
        matrices=[]
        cols=k+1+self.p+self.q
        if jac:
            M=raw[1][:,self.ids]
            matrices.append(sp.hstack([sp.csr_matrix((M.shape[0],k+1)),M,sp.csr_matrix((M.shape[0],self.q))],format='csr'))
            dW1=(-4*cfg["start_K"]*F*cap.parent.piece(v,2,1)
                  -2*cap.parent.piece(1-v,1,1))/F-W1/F-W2*v
            dW0=-4*cfg["start_K"]*F*cap.parent.piece(v,2)+2*cap.parent.piece(1-v,1)-W1*v
            # dW0/dF at fixed z uses W_v * (-v/F) = -v W1.
            ZB=self.spline(v)
            ZP=self.spline(v,1)/F
        for ij,(zz,Z,g,h) in enumerate([(zxx,D,aa,J*J),(zxy,E,ac,J*Q),(zyy,G,cc,Q*Q)]):
            fac=cfg["pde"]*(np.sqrt(2) if ij==1 else 1)/h
            r=zz-proj(grad,Z)-.5*W1*g
            values.append(fac*r)
            if not jac:continue
            S1=mul(proj(dual1,Z),grad)-mul(u*proj(N,Z),N)
            S2=mul(proj(dual2,Z),grad)-mul(w*proj(N,Z),N)
            if ij==0:S1-=mul(W1,A)
            elif ij==1:S1-=mul(.5*W1,C);S2-=mul(.5*W1,A)
            else:S2-=mul(W1,C)
            M=self.g.assemble({1:S1,2:S2,ij+3:-grad},None,None)[:,self.ids]
            scalar=self.ops[ij+3]-weighted(self.ops[1],proj(dual1,Z))-weighted(self.ops[2],proj(dual2,Z))-weighted(self.ops[0],.5*W2*g)
            q=self.unit[ij+3]-proj(dual1,Z)*self.unit[1]-proj(dual2,Z)*self.unit[2]-.5*g*(dW1+W2*self.unit[0])
            T=sp.hstack([sp.csr_matrix(q[:,None]),sp.csr_matrix(-.5*g[:,None]*ZP)],format='csr')
            matrices.append(weighted(sp.hstack([T,M,scalar],format='csr'),fac))
        rate=cfg["norm"]/self.z**2
        r=proj(grad,grad)-W0
        values.append(rate*r)
        if jac:
            M=self.g.assemble({1:mul(-2*u,grad),2:mul(-2*w,grad)},None,None)[:,self.ids]
            scalar=weighted(self.ops[1],2*u)+weighted(self.ops[2],2*w)-weighted(self.ops[0],W1)
            q=2*u*self.unit[1]+2*w*self.unit[2]-W1*self.unit[0]-dW0
            T=sp.hstack([sp.csr_matrix(q[:,None]),sp.csr_matrix(-ZB)],format="csr")
            matrices.append(rate*sp.hstack([T,M,scalar],format='csr'))
            R=sp.vstack(matrices,format="csr");R.eliminate_zeros()
            return np.concatenate(values),R
        return np.concatenate(values)

class Family:
    def __init__(self,cfg,times,seed):
        self.cfg=cfg;self.times=times;self.obj=[]
        y=hits(np.array(cfg["knots"]),cfg['off']);y=np.unique(np.r_[y,cfg["ys"]])
        n=cfg["nodes"]
        idx=np.unique(np.r_[np.rint(np.linspace(0,n//4,cfg['angles']+1)),np.rint(np.array(cfg['xs'])*n/8)]).astype(int)
        for t in times:self.obj.append(Patch(cfg,t,y,idx,(1-t)*seed[0]+t*seed[-1]))
        o=self.obj[0];self.k=o.k+1;self.d=o.p+o.q
        self.n=sum(v.n for v in self.obj)
        def select(q):
            ix=np.r_[0:self.k,q:q+self.d]
            return sp.csr_matrix((np.ones(len(ix)),(np.arange(len(ix)),ix)),shape=(len(ix),self.k+2*self.d))
        self.maps=[(1-t)*select(self.k)+t*select(self.k+self.d) for t in times]
    def evaluate(self,x,jac=False,info=False):
        data=[o.evaluate(M@x,jac,info) for o,M in zip(self.obj,self.maps)]
        if info:return [[d["potential_hessian"],d["potential_norm"],d["focal"][0]] for d in data]
        if jac:return np.concatenate([r[0] for r in data]),sp.vstack([r[1]@M for r,M in zip(data,self.maps)],format='csr')
        return np.concatenate(data)
    def initial(self,seed):
        o=self.obj[0];cfg=self.cfg
        y=np.linspace(0,1,6001);a=Grid(o.rim,cfg,y[1:-1],np.array([0]),False)
        J,D=a.jets(seed[0])[1:]
        # supply the correct nonzero entrance density.
        density=np.r_[o.z*cfg['scale'],J*D/W,0.]
        phi=cumulative_simpson(density,x=y,initial=0.)
        F=phi[-1];v=phi[1:-1]/F
        target=(J/W)**2-o.profile(F,np.zeros(o.k),v)
        b=np.linalg.lstsq(o.spline(v),target,rcond=1e-12)[0]
        pot=free(cfg["potential_knots"],4)
        q=phi-(F*cap.parent.piece(1-y,0)+o.z*cfg['scale']*cap.parent.piece(y,1)-cfg['scale']**2*cap.parent.piece(1-y,2))
        p=np.linalg.lstsq(pot(y),q,rcond=1e-12)[0]
        z=np.zeros((len(p),cfg["potential_modes"]+1));z[:,0]=p
        return np.r_[F,b,seed[0,o.ids],z.ravel(),seed[1,o.ids],z.ravel()]

def inspect(cfg,seed,x):
    o=Family(cfg,[0.,1.],seed);k=o.k;d=o.d
    y=hits(np.array(cfg["knots"]),[.043,.297,.573,.814,.967]);y=np.unique(np.r_[y,.00001,.0002,.998,.99997])
    n=cfg["nodes"];idx=np.unique(np.r_[0,n//4,5:n//4:16]).astype(int);rows=[]
    for t in [0.,.125,.25,.375,.5,.625,.75,.875,1.]:
        b=(1-t)*x[k:k+d]+t*x[k+d:];X=np.r_[x[:k],b];r=[]
        for yy in np.array_split(y,12):
            z=Patch(cfg,t,yy,idx,(1-t)*seed[0]+t*seed[1])
            r.append(z.evaluate(X,info=True))
        rows.append(dict(t=t,hess=max(q['potential_hessian'] for q in r),norm=max(q["potential_norm"] for q in r),
            focus=max(q['focal'][0] for q in r),pole=r[0]["pole"],period=float(x[0])))
    return rows


def inactive_geometry():
    import inspect,textwrap
    s=textwrap.dedent(inspect.getsource(cap.Grid.evaluate))
    s=s.replace("return weight*s*np.logaddexp(t/s,0.),weight*np.exp(-np.logaddexp(-t/s,0.))",
        "u=np.maximum(t,0.)\n        return weight*np.where(u<s,u*u/(2*s),u-s/2),weight*np.minimum(u/s,1.)")
    g=cap.__dict__.copy();exec(s,g);cap.Grid.evaluate=g['evaluate']
    s=textwrap.dedent(inspect.getsource(cap.Domain.evaluate))
    s=s.replace("r=.004*rate*np.logaddexp(z,0.)","r=.004*rate*np.where(z>.1,z-.05,np.maximum(z,0.)**2/.2)")
    s=s.replace("rate*np.exp(-np.logaddexp(-z,0.))","rate*np.clip(z/.1,0.,1.)")
    g=cap.__dict__.copy();exec(s,g);cap.Domain.evaluate=g['evaluate']

def main():
    inactive_geometry()
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    f=Path(cfg['sources'][0]['input'])
    assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sources'][0]['sha']
    seed=np.load(f,allow_pickle=False)["X"];x=None;rows=[]
    for j,st in enumerate(cfg['schedule']):
        cfg.update(st)
        obj=Family(cfg,cfg['phases'],seed)
        if x is None:x=obj.initial(seed)
        log("POTENTIAL_START",stage=j,actual=obj.evaluate(x,info=True),sites=obj.n)
        x=solve(obj,x,cfg)
        f=dest/f"potential-{j}.npz";np.savez_compressed(f,X=x,seed=seed)
        q=dict(stage=j,sha=hashlib.sha256(f.read_bytes()).hexdigest(),checks=inspect(cfg,seed,x))
        log("POTENTIAL_FAMILY",**q);rows.append(q)
        (dest/'potential.json').write_text(json.dumps(rows))
if __name__=='__main__':main()
