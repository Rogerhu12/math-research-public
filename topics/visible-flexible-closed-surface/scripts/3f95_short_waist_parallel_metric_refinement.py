"""Minimize the remaining E and F errors with real meridian and transverse position modes."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog


def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+".py"))
    obj=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


M=module("3f95_short_waist_exact_parallel_metric")
sha=lambda c: hashlib.sha256(np.ascontiguousarray(c).tobytes()).hexdigest()
dot=lambda a,b: np.sum(a*b,axis=-1)


class Outer(M.Outer):
    def __init__(self, n, coefficients):
        super().__init__()
        self.coeff=coefficients
        knots=np.r_[[0.]*5,np.linspace(0.,1.,n+1),[1.]*5]
        self.basis=BSpline(knots,np.eye(len(knots)-6),5)
        self.cached={}

    def coefficients(self,j,t):
        key=j,t.tobytes()
        if key not in self.cached:
            native=M.P.coefs(self,j,t)
            radial=None
            if j in (0,5):
                v,sgn=(1-t,-1) if j==0 else (t,1)
                x=(v-.045)/.955
                radial=np.stack([self.basis(x.clip(0,1),d)[:,3:-3]*(sgn/.955)**d for d in range(3)])
                radial[:,(x<0)|(x>1),:]=0.
            self.cached[key]=native,radial
        native,radial=self.cached[key]
        if radial is None:
            return native
        r,z,a,b,c=native
        dz,db,dc=(radial@self.coeff).transpose(2,0,1)
        sign=1 if j==0 else -1
        return r,z+sign*dz,a-3*db,b+db,c+sign*dc


class Mesh:
    def __init__(self,parent,n,nu,off):
        self.parent=parent
        self.t=np.unique(np.r_[0.,1.,.045,.14,.17,.21,.806,.88,.955, (np.arange(n)+off)/n])
        self.u=np.unique(np.r_[0.,np.pi/6,np.pi/3, 2*np.pi*(np.arange(nu)+off)/(3*nu)])
        e,g=parent.target(5,self.t)
        self.e,self.g=e[:,None],g[:,None]

    def values(self):
        _,v,u,a,b,c=self.parent.six(5,self.t,self.u,mark=False)
        E,F,G=dot(v,v),dot(v,u),dot(u,u)
        norm=np.cross(v,u)
        area=np.sqrt(dot(norm,norm))
        norm/=area[...,None]
        L,M,N=dot(norm,a),dot(norm,b),dot(norm,c)
        return E,F,G,L,M,N

    def residual(self,vals):
        E,F,G=vals[:3]
        return np.stack((E/self.e-1,F/np.sqrt(self.e*self.g),G/self.g-1),axis=-1)

    def stats(self, vals):
        E,F,G,L,M,N=vals
        trace=(G*L-2*F*M+E*N)/(E*G-F*F)
        det=(L*N-M*M)/(E*G-F*F)
        k=(abs(trace)+np.sqrt(np.maximum(0.,trace**2-4*det)))/2
        e,f,g=self.residual(vals).transpose(2,0,1)
        peak=(abs(e+g)+np.hypot(e-g,2*f))*.5
        at=np.unravel_index(np.argmax(peak),peak.shape)
        ka=np.unravel_index(np.argmax(k),k.shape)
        return dict(peak=float(peak[at]),K=float(k[ka]),E=float(abs(e).max()),F=float(abs(f).max()),
                    G=float(abs(g).max()),at=[self.t[at[0]],self.u[at[1]]],K_at=[self.t[ka[0]],self.u[ka[1]]])

    def curvature_rays(self,vals):
        E,F,G,L,M,N=vals
        i=1/np.sqrt(E)
        m=1/np.sqrt(G-F*F/E)
        b=-F*m/E
        e,h,g=L*i*i,i*(L*b+M*m),L*b*b+2*M*b*m+N*m*m
        rays=[]
        for sign in (1,-1):
            ang=.5*np.arctan2(sign*2*h,sign*(e-g))
            val=(sign*(e+g)+np.hypot(e-g,2*h))*.5
            ids=np.argsort(val.ravel())[-60:]
            q=np.sin(ang)
            rays.append((ids,(i*np.cos(ang)+b*q).ravel()[ids],(m*q).ravel()[ids],sign))
        return rays

    @staticmethod
    def curvature_values(vals,rays):
        E,F,G,L,M,N=[a.ravel() for a in vals]
        return np.concatenate([sign*(L[ix]*p*p+2*M[ix]*p*q+N[ix]*q*q)/(E[ix]*p*p+2*F[ix]*p*q+G[ix]*q*q)
                               for ix,p,q,sign in rays])


def linearize(parent,meshes):
    base=parent.coeff
    actual=[m.values() for m in meshes]
    rays=[m.curvature_rays(v) for m,v in zip(meshes,actual)]
    def rows(entries):
        residual=np.concatenate([m.residual(v).reshape(-1,3) for m,v in zip(meshes,entries)])
        curvature=np.concatenate([m.curvature_values(v,r) for m,v,r in zip(meshes,entries,rays)])
        return residual,curvature
    ref,k0=rows(actual)
    J,K=[],[]
    try:
        for i in range(base.size):
            ci=base.astype(complex)
            ci.flat[i]+=1e-20j
            parent.coeff=ci
            z,k=rows([m.values() for m in meshes])
            J.append(z.imag/1e-20)
            K.append(k.imag/1e-20)
    finally:
        parent.coeff=base
    J,K=np.stack(J,axis=-1),np.stack(K,axis=-1)
    rng=np.random.default_rng(39021)
    probe=rng.normal(size=base.shape)*.001
    try:
        samples=[]
        for h in (1e-5,-1e-5):
            parent.coeff=base+h*probe
            samples.append(rows([m.values() for m in meshes]))
    finally:
        parent.coeff=base
    errors=[float(abs((s1-s2)/2e-5-mat@probe.ravel()).max())
            for s1,s2,mat in zip(samples[0],samples[1],(J,K))]
    if max(errors)>2e-5:
        raise ArithmeticError(("physical covector finite difference",errors))
    return ref,k0,J,K,errors


def price(r,J,trial,seen):
    out=[]
    for sign in (1,-1):
        e,f,g=trial.T
        h=.5*np.arctan2(sign*2*f,sign*(e-g))
        top=.5*(sign*(e+g)+np.hypot(e-g,2*f))
        for i in np.argsort(top)[-200:]:
            key=i,sign,round(float(h[i]),6)
            if key in seen:
                continue
            seen.add(key)
            p,q=np.cos(h[i]),np.sin(h[i])
            w=sign*np.array([p*p,2*p*q,q*q])
            out.append((w@r[i],w@J[i]))
    return out


def step(parent,meshes,curvature_limit):
    base=parent.coeff.copy()
    old=[m.stats(m.values()) for m in meshes]
    peak=max(row["peak"] for row in old)
    r,k0,J,K,errors=linearize(parent,meshes)
    seen=set()
    rows=price(r,J,r,seen)
    best=None
    for exchange in range(4):
        b=np.array([row[0] for row in rows])
        a=np.array([row[1] for row in rows])
        miss=None
        for trust in (.0008,.0024,.006):
            metric=np.column_stack((a*trust/peak,-np.ones(len(a))))
            walls=np.column_stack((K*trust,np.zeros(len(K))))
            sol=linprog(np.r_[np.zeros(base.size),1.],A_ub=np.concatenate((metric,walls)),
                b_ub=np.r_[-b/peak,np.minimum(.15,curvature_limit-k0)],bounds=[(-1.,1.)]*base.size+[(0.,None)],method="highs")
            if not sol.success:
                continue
            delta=trust*sol.x[:-1].reshape(base.shape)
            for alpha in (1.,.6,.3,.12,.05,.015):
                parent.coeff=base+alpha*delta
                values=[m.values() for m in meshes]
                scores=[m.stats(v) for m,v in zip(meshes,values)]
                worst=max(q["peak"] for q in scores)
                if alpha==1 and (miss is None or worst<miss[0]):
                    miss=worst,np.concatenate([m.residual(v).reshape(-1,3) for m,v in zip(meshes,values)])
                if all(x["peak"]<y["peak"] and x["K"]<curvature_limit for x,y in zip(scores,old)) and (best is None or worst<best[0]):
                    best=worst,parent.coeff.copy(),scores,dict(alpha=alpha,trust=trust,exchange=exchange,jac_fd=errors)
        if miss is None:
            break
        rows+=price(r,J,miss[1],seen)
    parent.coeff=base if best is None else best[1]
    return best


def main(o):
    coeff=np.zeros((o.spans-1,3))
    if o.warm:
        with np.load(o.warm,allow_pickle=False) as f:
            assert str(f["target"])=="R395-original-angular-mean-and-original-inner-marks"
            assert str(f["basis"])=="waist-v-.045-1-clamped-z-b-c"
            coeff=f["c"].copy()
        assert coeff.shape==(o.spans-1,3) and sha(coeff)==o.expected
    p=Outer(o.spans,coeff)
    fit=[Mesh(p,o.rad,o.angles,.317),Mesh(p,o.rad+7,o.angles+9,.617)]
    test=Mesh(p,o.rad+29,o.angles+35,.783)
    print("initial",sha(coeff),json.dumps([m.stats(m.values()) for m in fit+[test]]),flush=True)
    for i in range(o.steps):
        new=step(p,fit,2.695)
        if new is None:
            print("no accepted actual ray",i+1,flush=True)
            break
        _,coeff,scores,info=new
        np.savez(o.out,c=coeff,target="R395-original-angular-mean-and-original-inner-marks",
                 basis="waist-v-.045-1-clamped-z-b-c",spans=o.spans)
        print("accepted",i+1,sha(coeff),json.dumps(dict(fit=scores,test=test.stats(test.values()),**info)),flush=True)
    for n,nu,phase,offset in ((57,103,0.,.52),(77,129,1.,.293),(99,171,.736,.399)):
        print("whole",json.dumps(M.observe(p,n,nu,phase*M.PERIOD,offset)),flush=True)
    u=2*np.pi*np.arange(3)/3
    ends=[p.six(0,[0.],u,h)[0][0] for h in (0.,M.PERIOD)]
    norms=[np.sqrt(np.mean(dot(e-e.mean(axis=0),e-e.mean(axis=0)))) for e in ends]
    print("material",sha(p.coeff),abs(norms[0]-norms[1]),flush=True)


if __name__=="__main__":
    a=argparse.ArgumentParser()
    a.add_argument("out",type=Path)
    a.add_argument("--spans",type=int,default=14)
    a.add_argument("--steps",type=int,default=8)
    a.add_argument("--rad",type=int,default=39)
    a.add_argument("--angles",type=int,default=47)
    a.add_argument("--warm",type=Path)
    a.add_argument("--expected")
    main(a.parse_args())
