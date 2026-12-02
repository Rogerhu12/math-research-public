"""Exchange actual nonlinear eigenvalue contacts in a tangentially relaxed R435 packet span."""
import argparse
import hashlib
import importlib.util
import os
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import eigh
from scipy.optimize import minimize

# Reuse the published producer and its derivative/witness code.
loc=Path(__file__).resolve().parent
for choice in ("relaxed_stress.py","fdae-fixed-relaxed-stress.py","fdae-fixed-characteristic-stress.py"):
    if (loc/choice).exists():break
else:raise FileNotFoundError("put the relaxed-stress producer beside this file")
spec=importlib.util.spec_from_file_location("relaxed_characteristics",loc/choice)
rel=importlib.util.module_from_spec(spec);spec.loader.exec_module(rel)
base=rel.base
GRIDS=base.GRIDS+[(887,193,.913)]


def sample_contacts(A,grids,parent,z,threshold,cap,pool):
    choices={}
    for gi,grid in enumerate(grids):
        for ri,rec in enumerate(grid.records):
            j,t=rec[:2];v,u=base.frame(z,grid,rec)
            e,f,g=base.strains(v,u); mag=base.magnitude(e,f,g)
            ix,iu=np.nonzero(mag>=threshold)
            q=A.qpos(grid.s,j,t)
            for i,k in zip(ix,iu):
                uq=float(grid.u[k]); val=float(mag[i,k]); sign=int(e[i,k]+g[i,k]<0)
                bin_key=(j,int(q[i]*330),int(uq*105),sign)
                if val>choices.get(bin_key,(-1,))[0]:
                    choices[bin_key]=(val,gi,ri,i,k)
    top=sorted(choices.values(),reverse=True)[:cap]
    grouped={}
    for _,gi,ri,i,k in top:grouped.setdefault((gi,ri),[]).append((i,k))
    contacts={}
    for (gi,ri),ik in grouped.items():
        grid=grids[gi];rec=grid.records[ri]
        i,k=np.asarray(ik).T
        v,u=base.frame(parent,grid,rec);dv,du=base.derivatives(pool,grid,rec)
        for ii,kk in zip(i,k):
            contacts[(gi,ri,int(ii),int(kk))]=(v[ii,kk],u[ii,kk],dv[ii,kk],du[ii,kk])
    return contacts


class Envelope:
    def __init__(self,rows):
        self.v,self.u,self.dv,self.du=[np.stack(group) for group in zip(*rows)]
        self.last=None;self.last_result=None
    def evaluate(self,a):
        if self.last is not None and np.array_equal(a,self.last):return self.last_result
        v=self.v+self.dv@a;u=self.u+self.du@a
        e,f,g=base.strains(v,u)
        e1=np.einsum("ic,icn->in",v,self.dv)*2
        f1=np.einsum("ic,icn->in",u,self.dv)+np.einsum("ic,icn->in",v,self.du)
        g1=np.einsum("ic,icn->in",u,self.du)*2
        mid=(e+g)/2; axis=(e-g)/2; radius=np.hypot(axis,f)
        dmid=(e1+g1)/2
        dr=(axis[:,None]*(e1-g1)/2+f[:,None]*f1)/np.maximum(1e-20,radius[:,None])
        values=np.r_[mid+radius,-mid+radius]*1e6
        jac=np.vstack([dmid+dr,-dmid+dr])*1e6
        self.last=a.copy(); self.last_result=(values,jac)
        return values,jac
    def minimize(self,seed,trust,maxiter):
        seed=np.clip(seed,-trust,trust)
        n=len(seed); obj=np.r_[np.zeros(n),1.]
        def fun(variable):return variable[-1]-self.evaluate(variable[:-1])[0]
        def jac(variable):
            J=self.evaluate(variable[:-1])[1]
            return np.column_stack([-J,np.ones(len(J))])
        initial=np.r_[seed,max(self.evaluate(seed)[0])+.005]
        return minimize(lambda y:y[-1],initial,jac=lambda y:obj,method="SLSQP",
                 bounds=[(-trust,trust)]*n+[(0,None)],constraints=[dict(type="ineq",fun=fun,jac=jac)],
                 options=dict(ftol=1e-9,maxiter=maxiter))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for nm in ("scripts","parent","reference","out"):p.add_argument("--"+nm,type=Path,required=True)
    p.add_argument("--allow-parent",required=True);p.add_argument("--spans",type=int,default=512);p.add_argument("--degree",type=int,default=121)
    p.add_argument("--fit-radial",type=int,default=639);p.add_argument("--fit-angles",type=int,default=119)
    p.add_argument("--sites",type=int,default=4);p.add_argument("--rates",type=float,nargs="+",default=[.63,.81])
    p.add_argument("--radial-width",type=float,default=.031);p.add_argument("--angular-width",type=float,default=.13)
    p.add_argument("--power",type=float,default=5);p.add_argument("--damping",type=float,default=1e-8)
    p.add_argument("--scale",type=float,default=.009);p.add_argument("--trust",type=float,default=1.5)
    p.add_argument("--cap",type=int,default=320);p.add_argument("--cutoff",type=float,default=.88)
    p.add_argument("--rounds",type=int,default=3);p.add_argument("--seeds",type=float,nargs="+",default=[0.,.65,-.65])
    p.add_argument("--maxiter",type=int,default=80);p.add_argument("--fractions",type=float,nargs="+",default=[1.,.35,.1])
    opt=p.parse_args();sys.path.insert(0,str(opt.scripts));A=__import__("3f95_strong_waist_r410_span_exchange")
    F=A.W.Waist(opt.parent,opt.reference)
    if (F.field_id,F.metric_id)!=(opt.allow_parent,base.REF):raise ValueError("parent/fixed metric mismatch")
    s=A.N.Eq.space(A.N.A,F.m,opt.spans,np.arange(1,opt.degree+1),3);phy=A.N.Physical(s)
    raw=A.N.Eq.load(opt.parent,s);c= A.unpack(phy,raw)
    if not np.array_equal(phy.pack(c),raw):raise ArithmeticError("parent basis transfer")
    opt.out.mkdir(parents=True,exist_ok=True)
    def save(path,y):
        tmp=path.with_suffix(".tmp.npz")
        np.savez(tmp,c=phy.pack(y),spans=s.spans,ks=s.ks,eps=F.m.eps,roots=F.m.bs,equator_multiplicity=3);os.replace(tmp,path)
    fit=A.Grid(F,s,phy,opt.fit_radial,opt.fit_angles,0.)
    grids=[A.Grid(F,s,phy,*spec) for spec in GRIDS]
    before=[g.score(c)[0] for g in grids];old=max(r["peak"] for r in before)
    base.emit("start",parent=F.field_id,metric=F.metric_id,settings={k:str(v) if isinstance(v,Path) else v for k,v in vars(opt).items()},
              rows=before,maximum=old,grids=GRIDS,unknowns=c.size)
    sites,peak=rel.asymptotic_sites(A,fit,c,opt);pool=rel.relaxed(A,fit,c,sites,peak,opt)
    grad,gn,stress,unit=base.assemble(fit,c,pool,peak,opt)
    d,V=eigh(unit); valid=d>max(d)*1e-12;Z=V[:,valid]/np.sqrt(d[valid])
    lam,V=eigh(Z.T@(gn+stress)@Z);pool=np.einsum("rks,sn->rkn",pool,(Z@V)*opt.scale,optimize=True)
    n=pool.shape[-1];base.emit("span",dimension=n,contacts=sites,eigenvalues=lam.tolist())
    active=sample_contacts(A,grids,c,c,opt.cutoff*old,opt.cap,pool)
    best=None;lastseed=np.zeros(n)
    for it in range(opt.rounds):
        env=Envelope(active.values())
        if it==0:
            rng=np.random.default_rng(469);z=rng.normal(size=n);z/=np.linalg.norm(z)
            a0=z*.11;eps=3e-5;v0,J=env.evaluate(a0)
            fd=(env.evaluate(a0+eps*z)[0]-env.evaluate(a0-eps*z)[0])/(2*eps)
            defect=np.max(abs(fd-J@z))/max(1,np.max(abs(J@z)))
            if defect>4e-5:raise ArithmeticError(("contact derivative",defect))
            base.emit("derivative-check",relative_error=defect)
        seeds=opt.seeds if it==0 else [None]
        batch=[]
        for s0 in seeds:
            seed=lastseed.copy() if s0 is None else np.r_[s0,np.zeros(n-1)]
            r=env.minimize(seed,opt.trust,opt.maxiter)
            a=r.x[:-1];mu=float(max(env.evaluate(a)[0]))
            base.emit("optimizer",round=it+1,rows=len(active),seed=s0,success=bool(r.success),status=int(r.status),iterations=r.nit,
                      epigraph=float(r.x[-1]),maximum_on_contacts_ppm=mu,norm=float(np.linalg.norm(a)))
            batch.append((mu,a))
        _,a=min(batch,key=lambda row:row[0]);lastseed=a.copy()
        step=np.einsum("rkn,n->rk",pool,a,optimize=True);full=c+step;full_peak=None
        for f in opt.fractions:
            y=c+f*step;rows=[g.score(y)[0] for g in grids];high=max(r["peak"] for r in rows)
            if f==1:full_peak=high
            geom=all(r["K"]<2.7 and r["rho"]>.40 and r["D"]<3.70 and r["support"]>.370 and r["offset"]<1.8 for r in rows)
            material=None;field=None
            if geom and high<old and (best is None or high<best[0]):
                path=opt.out/"trial.npz";save(path,y);material=A.Witness.compute(path)["decimal_lower_down"]
                if material>.1852:
                    path=opt.out/("round-"+str(it+1)+".npz");save(path,y);save(opt.out/"field.npz",y)
                    field=hashlib.sha256(phy.pack(y).tobytes()).hexdigest()
                    best=(high,it+1,f,field,hashlib.sha256(path.read_bytes()).hexdigest(),material)
            base.emit("trial",round=it+1,fraction=f,maximum=high,rows=rows,sampled_geometry=geom,material=material,accepted=field)
        if full_peak is None:full_peak=max(g.score(full)[0]["peak"] for g in grids)
        if it+1<opt.rounds:active.update(sample_contacts(A,grids,c,full,.93*full_peak,opt.cap,pool))
    base.emit("terminal",best=best,parent=F.field_id,old=old)

if __name__=="__main__":main()
