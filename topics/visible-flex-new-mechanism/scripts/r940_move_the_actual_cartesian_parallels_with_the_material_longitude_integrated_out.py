"""Solve in Cartesian coordinates with the exact longitudinal equation replaced by a spectral primitive."""
from pathlib import Path
import numpy as np
import json,sys,hashlib
from scipy import sparse as sp
import r940_continuous_time_polar_controls_and_two_spectral_hinges_on_the_moving_analytic_oval as cap
from r940_continuous_time_polar_controls_and_two_spectral_hinges_on_the_moving_analytic_oval import mul,norm,proj,weighted,Rim,Domain,hits,solve,log,Grid

def primitive(na):
    # DCT-I interpolation, mean removed, integrated in the x coordinate [0,2].
    k=np.arange(1,na)
    w=np.ones(na+1)/na;w[[0,-1]]*=.5
    phase=np.pi/na*np.outer(np.arange(na+1),k)
    A=(np.sin(phase)*(4/(np.pi*k)))@np.cos(phase).T*w[None,:]
    return w,A

class Rings(Grid):
    def evaluate(self,x,jac=False,info=False,points=False):
        if points:return super().evaluate(x,False,False,True)
        cfg=self.cfg
        self.cfg=dict(cfg,metric=0.,excess=0.)
        try:raw=super().evaluate(x,jac,info)
        finally:self.cfg=cfg
        Y,J,D=self.jets(x);X,E,F,_,G,_=Y
        na=len(self.ix);ny=len(self.y)
        assert np.max(abs(self.ix*(8./self.rim.n)-np.linspace(0,2,na)))<1.e-12
        w,P=primitive(na-1)
        lam=norm(E)
        T=mul(1/lam,E)
        h=proj(T,F);V=F-mul(h,T)
        U=norm(V);q=proj(T,G)
        def rows(u):return u.reshape(ny,na)
        def avg(u):return np.repeat(rows(u)@w,na)
        def integ(u):return (rows(u)@P.T).ravel()
        H=avg(lam);c=avg(q)/H
        S=h-integ(q-c*lam)
        a=H/J;b=S/D;r=U/D
        uu=a*a;uv=a*b;vv=b*b+r*r
        g=.5*(uu+vv);gap=np.hypot(.5*(uu-vv),uv)
        if info:
            def hit(z):
                at=int(z.argmax());i,j=divmod(at,na)
                return [float(z[at]),float(self.y[i]),float(8*self.ix[j]/self.rim.n),X[at].tolist()]
            raw['old']=raw['spec']
            raw['spec']=hit(abs(g-1)+gap)
            raw.update(ring=hit(abs(a-1)),shear=hit(abs(b)),speed=hit(abs(r-1)),
                       density=[float(min(lam/H)),float(max(lam/H))])
            return raw
        vals=[raw[0] if jac else raw]
        if jac:
            parts=[raw[1]]
            # delta S=delta h-(P-P(lam)*average/H)(delta q-c*delta lam).
            mx=sp.kron(sp.eye(ny),np.ones((na,1))*w[None,:],format="csr")
            ip=sp.kron(sp.eye(ny),P,format="csr")-weighted(mx,integ(lam)/H)
            Ja=mx@self.assemble({1:mul(1/J,T)},-a/J,None)
            Jh=self.assemble({1:mul(1/(lam*D),V),2:mul(1/D,T)},None,-b/D)
            Jq=self.assemble({1:mul(1/D,mul(1/lam,G-mul(q,T))-mul(c,T)),4:mul(1/D,T)},None,None)
            Jb=Jh-ip@Jq
            Jr=self.assemble({1:mul(-h/(lam*D*U),V),2:mul(1/(D*U),V)},None,-r/D)
        def add(z,x,y,w):
            vals.append(z)
            if jac:parts.append(weighted(Ja,x)+weighted(Jb,y)+weighted(Jr,w))
        z=np.zeros_like(U);m=cfg["metric"];s=m*np.sqrt(2)
        add(m*(uu-1),2*m*a,z,z)
        add(s*uv,s*b,s*a,z)
        add(m*(vv-1),z,2*m*b,2*m*r)
        angle=.5*np.arctan2(2*uv,uu-vv)
        for sign in [1,-1]:
            t,u=np.cos(angle),np.sin(angle)
            if sign<0:t,u=-u,t
            A=t*a+u*b;B=u*r
            k=(sign*(A*A+B*B-1)-cfg["limit"])/cfg["spec_soft"]
            y=cfg["excess"]*cfg["spec_soft"]*np.logaddexp(k,0)
            d=2*sign*cfg["excess"]*np.exp(-np.logaddexp(-k,0))
            add(y,d*t*A,d*u*A,d*u*B)
        if not jac:return np.concatenate(vals)
        W=sp.vstack(parts,format="csr");W.eliminate_zeros()
        return np.concatenate(vals),W

class Physical(Domain):
    def __init__(self,rim,cfg,y,ix):
        n=cfg["angles"]
        ix=np.linspace(0,rim.n//4,n+1).astype(int)
        super().__init__(rim,cfg,y,ix)
        self.obj.__class__=Rings

def check(cfg,t,x):
    o=Rim(cfg,t);y=hits(np.array(cfg["knots"]),[.032,.193,.347,.555,.759,.971])
    y=np.unique(np.r_[y,.00001,.00015,.001,.998,.99996])
    ix=np.linspace(0,o.n//4,257).astype(int)
    allv=[]
    for p in np.array_split(y,17):
        g=Rings(o,cfg,p,ix,False)
        q=g.evaluate(x,info=True);X,N=g.evaluate(x,points=True)
        q.update(rad=float(max(norm(X))),mirror=float(max(cfg["R"]*abs(N[:,2])/np.maximum(1.e-14,X[:,2]))))
        allv.append(q)
    out={k:max(v[k] for v in allv) for k in ["spec","ring","shear","speed","focal","rad","mirror","old"]}
    out['min_density']=min(v['density'][0] for v in allv)
    out['min_area']=min(v['area'] for v in allv)
    return out

def main():
    cap.Domain=Physical
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    f=Path(cfg['sources'][0]['input'])
    assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sources'][0]['sha']
    X=np.load(f,allow_pickle=False)['X'];data=[]
    for j,level in enumerate(cfg["schedule"]):
        cfg.update(level)
        M=cap.Family(cfg,cfg['phases'])
        x=M.pack(X)
        log("RINGS_START",stage=j,values=M.evaluate(x,info=True),sites=M.n)
        x=solve(M,x,cfg)
        k=M.k;X=M.fields(x)[[0,-1]]
        del M
        f=dest/f"parallel-{j}.npz"
        np.savez_compressed(f,X=X,times=[0.,1.],knots=cfg['knots'],na=cfg['na'],k=k)
        result={}
        for t in [0.,1.,.5,.25,.75,.125,.375,.625,.875]:
            y=(1-t)*X[0]+t*X[1];y[3:3+k]=X[0,3:3+k]
            result[str(t)]=check(cfg,t,y)
        row=dict(stage=j,sha=hashlib.sha256(f.read_bytes()).hexdigest(),checks=result)
        log("PARALLEL_FIELDS",**row)
        data.append(row)
        (dest/'parallel.json').write_text(json.dumps(data))
        for key in ['spec','focal']:
            for v in sorted([q[key] for q in result.values()],reverse=True):
                if not np.any(np.isclose(cfg["ys"],v[1],atol=.0005)):cfg["ys"].append(v[1])
if __name__=='__main__':main()
