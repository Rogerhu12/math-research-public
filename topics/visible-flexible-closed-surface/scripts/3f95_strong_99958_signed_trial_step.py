"""Continue the actual certified strong field with marked-distance and two-rim energy shape rows."""
import argparse
import copy
import hashlib
import importlib.util
import json
import os
from pathlib import Path

for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[key]="1"

import numpy as np
from scipy.optimize import linprog

ROOT=Path(__file__).resolve().parent


def checked(name, digest):
    path=ROOT/(name+".py")
    if hashlib.sha256(path.read_bytes()).hexdigest()!=digest:
        raise ValueError(("Unexpected scientific source",name))
    spec=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


history=checked("3f95_strong_99958_canonical_history","f87b4b145c97429baa0061fbf673646f49398aedea47b27483e31d29f212bbef")
shape=checked("3f95_strong_99958_two_rim_shape","b316259a70ab5645dead693dad9a40246c8461b83cb79d1d2c52b7312fca4fce")
marks=checked("3f95_strong_99958_marked_distances","1d1f0024a05ba0b505ca70e1b9b462081f258991cf8a608f44c5ae8807747be6")
canon=history.canon
legacy=canon.legacy


class PhysicalTrials:
    def __init__(self,field,options):
        self.F=field
        self.o=options
        self.ref=shape.load_reference()
        self.modes=tuple(options.energy_modes)
        self.nt=options.radial_degree
        self.nu=options.energy_angles
        self.scalar=canon.Moment(field,self.nt,self.nu)
        self.t,self.u,self.p,self.ds,self.x,self.length=self.ref.nodes(field,self.nt,self.nu)
        self.marker_nodes=marks.quadrature(field,self.nt)
        if self.scalar.V.shape!=(len(self.t),self.nu,3):
            raise ArithmeticError("Trial and canonical scalar quadratures differ")
        self.base_active=None

    def physical_tangents(self,W):
        r0,r1=self.scalar.r
        a0,a1=self.scalar.a
        d=W-self.F.W
        V=self.scalar.V+np.einsum("tk,uck->tuc",r1@d,a0,optimize=True)
        U=self.scalar.U+np.einsum("tk,uck->tuc",r0@d,a1,optimize=True)
        return V,U

    def make_boundaries(self,W):
        data,probes,rows=shape.matrices_and_rows(self.ref,self.F,W,self.nt,self.nu,self.modes)
        active=[i for i,p in enumerate(probes) if p["signed_violation"]>self.o.minimum_violation]
        self.boundaries=[]
        kept=[]
        for i in active:
            p=probes[i]
            info=dict(side=p["side"],index=p["index"],violation=p["signed_violation"])
            # v^T Qbar^{-1}v >= 2v^T w-w^T Qbar w for any fixed w. The row at the
            # current position uses w=Qbar^{-1}v, and reevaluation holds w fixed.
            if p["side"]=="lower":
                H=self.ref.reference(self.length,self.modes)
                w=np.linalg.cholesky(H).T@p["coefficients"]
                offset=float(2*p["vector"]@w-w@w-1)
            else:
                offset=0.
            self.boundaries.append((info,p["coefficients"],offset))
            kept.append(rows[i])
        legacy.emit("selected-signed-boundary-witnesses",spectrum=data,witnesses=[q[0] for q in self.boundaries])
        return kept

    def make_markers(self,W):
        data,rows=marks.diagnostic(self.F,W,self.nt,self.o.marker_angles,self.o.momenta,2)
        order=np.argsort([-p["signed_lower"] for p in data["witnesses"]])
        self.marked=[]
        kept=[]
        t,g,ds,w,B=self.marker_nodes
        for i in order:
            p=data["witnesses"][i]
            if p["signed_lower"]<=self.o.minimum_violation or len(kept)>=self.o.mark_limit:
                continue
            rate,shift,_,distance=marks.clairaut(g,ds,w,B,p["c"])
            self.marked.append((p,rate,p["start"]+shift,distance))
            kept.append(rows[i])
        legacy.emit("selected-marked-distance-witnesses",profile=data["profile"],witnesses=[q[0] for q in self.marked])
        return kept

    def trial_values(self,W,scalars=None):
        if scalars is None:
            scalars=self.scalar.measure(W)
        out=[scalars[0],scalars[2]]
        if self.boundaries:
            V,U=self.physical_tangents(W)
            area=np.linalg.norm(np.cross(V,U),axis=-1)
            a1=self.p[:,None]*np.sum(U*U,axis=-1)/area-1
            a2=np.sum(V*V,axis=-1)/(self.p[:,None]*area)-1
            b=-np.sum(V*U,axis=-1)/area
            z=(self.ds*self.p)[:,None]/self.nu
            offsets=np.array([q[2] for q in self.boundaries])
            C=np.column_stack([q[1] for q in self.boundaries])
            upper=np.array([q[0]["side"]=="upper" for q in self.boundaries])
            for i in range(0,len(self.t),6):
                s=slice(i,min(i+6,len(self.t)))
                hx,hu,_=self.ref.basis(self.x[s],self.u,self.length,self.modes)
                x=hx@C
                y=hu@C
                for j,is_upper in enumerate(upper):
                    first,second,cross=(a1[s],a2[s],b[s]) if is_upper else (a2[s],a1[s],-b[s])
                    offsets[j]-=np.sum(z[s]*(first*x[...,j]**2 + 2*cross*x[...,j]*y[...,j]+second*y[...,j]**2))
            out.extend(offsets.tolist())
        t,_,ds,w,_=self.marker_nodes
        F=copy.copy(self.F)
        F.W=W
        weight=(ds[:,None]*w).ravel()
        for p,rate,u,distance in self.marked:
            V,U=marks.jets(F,t,u)
            ell=np.sum(weight*np.linalg.norm(V+rate[:,None]*U,axis=1))
            out.append(float(1-(ell/distance)**2))
        return np.array(out)

    def prepare(self,W):
        scalars,rows=self.scalar.measure(W,True)
        dnrows=self.make_boundaries(W)
        markrows=self.make_markers(W)
        values=self.trial_values(W,scalars)
        anchors=[p[0]["violation"] for p in self.boundaries]+[p[0]["signed_lower"] for p in self.marked]
        if len(anchors) and np.max(abs(np.array(anchors)-values[2:]))>2e-11:
            raise ArithmeticError(("Signed integral witness definitions differ",anchors,values[2:].tolist()))
        rows=np.stack([*rows,*dnrows,*markrows])
        if self.base_active is None:
            r=np.arange(len(W))[:,None]
            k=np.arange(W.shape[1])[None,:]
            d=3e-6*np.sin(.21*r+.142*k+.317)*np.exp(-k/24)
            h=.035
            fd=(self.trial_values(W+h*d)-self.trial_values(W-h*d))/(2*h)
            analytic=rows.reshape(len(rows),-1)@d.ravel()
            err=float(np.max(abs(fd-analytic)))
            legacy.emit("actual-marked-and-boundary-adjoint",finite=fd.tolist(),analytic=analytic.tolist(),error=err)
            if err>2e-9:
                raise ArithmeticError("The actual signed physical gradients disagree with centered differences")
        self.base_active=values.copy()
        return values,rows

    def allowed(self,now,prior):
        # Signed tests use a necessary one-sided condition. An improved negative bound is free.
        if np.max(abs(now[:2])-abs(prior[:2]))>1.5e-6:
            return False
        return np.all(now[2:]<=np.maximum(.6e-6,prior[2:])+np.maximum(.6e-6,.015*np.maximum(0,prior[2:])))


def bounded_lp(A,b,base,dirs,rows,values,level,exchange):
    n=len(dirs)
    J=rows.reshape(len(rows),-1)@dirs.reshape(n,-1).T
    for fraction,extra in ((.04,0.),(.008,.1e-6),(0.,.5e-6),(0.,np.inf)):
        support=np.column_stack((A/base,-np.ones(len(A))))
        budget=-b/base
        if np.isfinite(extra):
            upper=np.r_[np.maximum(.55e-6,(1-fraction)*abs(values[:2])),
                        np.maximum(.55e-6,(1-fraction)*values[2:])]+extra
            lower=-upper[:2]
            H=np.vstack((J,-J[:2]))
            budgets=np.r_[upper-values,values[:2]-lower]
            support=np.vstack((support,np.column_stack((H/1e-5,np.zeros(len(H))))))
            budget=np.r_[budget,budgets/1e-5]
        result=linprog(np.r_[np.zeros(n),1.],A_ub=support,b_ub=budget,
                       bounds=[(-1.,1.)]*n+[(0.,1.000001)],method="highs",
                       options={"dual_feasibility_tolerance":1e-9,"primal_feasibility_tolerance":1e-9})
        if result.success:
            legacy.emit("signed-witness-exchange",level=level,exchange=exchange,contraction=fraction,
                        fallback=not np.isfinite(extra),predicted=(values+J@result.x[:n]).tolist())
            return result
    return result


def solve_inputs(o):
    F,D,W,selected,offset=history.inputs(o)
    source=Path(__file__)
    def save(path,C,parent,chart):
        if chart!=F.ids[-1]:
            raise ValueError("Changed material chart")
        history.save_exact(F,path,C,parent,canon.digest(source))
    F.save=save
    trials=PhysicalTrials(F,o)
    def joined_basis(q,base,W):
        local,piv=D.basis(q,base)
        values,rows=trials.prepare(W)
        extra=trials.scalar.directions(rows,values,base)
        return np.concatenate((local,extra)),piv,rows,values
    old=Path(legacy.__file__).read_text()
    core=old[old.index("def solve(o,physical,clock):"):old.index('if __name__=="__main__":')]
    def once(a,b):
        nonlocal core
        if core.count(a)!=1:
            raise ValueError(("The frozen scientific return site changed",a))
        core=core.replace(a,b)
    once("F=Field(o,physical,clock);D=Observer(F);W=F.W.copy();selected=physical;history=[];",
         "F,D,W,selected=prior;history=[];")
    once("dirs,piv=D.basis(q,base);cuts={};",
         'dirs,piv,rows,values=joined_basis(q,base,W);emit("physical-invariant-controls",level=offset+level+1,values=values.tolist(),directions=len(dirs));cuts={};')
    a=core.index("res=linprog(")
    b=core.index("            if not res.success:",a)
    core=core[:a]+"res=bounded_lp(A,b,base,dirs,rows,values,offset+level+1,ex+1)\n"+core[b:]
    once("dual=-np.asarray(res.ineqlin.marginals);slack=np.asarray(res.ineqlin.residual)",
         "dual=-np.asarray(res.ineqlin.marginals)[:len(keys)];slack=np.asarray(res.ineqlin.residual)[:len(keys)]")
    once('proof=o.work/f"fixed-chart-geometry-{level+1}-{k}.json"',
         '''now=meter.trial_values(C)
            if not meter.allowed(now,values):
                emit("actual-two-rim-trial-rejection",level=offset+level+1,actual=now.tolist(),prior=values.tolist());continue
            proof=o.work/f"fixed-chart-geometry-{level+1}-{k}.json"''')
    once('history.append(item);emit("actual-certified-fixed-chart-step",**item);break',
         'item.update(canonical_level=offset+level+1,fixed_witnesses_before=values.tolist(),actual_witnesses=now.tolist(),compact_mixing=compact(coef));history.append(item);emit("signed-physical-certified-step",**item);break')
    once("result=dict(starting_physical=F.ids[5],","result=dict(starting_physical=previous_sha,")
    env=dict(legacy.__dict__)
    env.update(prior=(F,D,W,selected),offset=offset,previous_sha=canon.digest(selected),joined_basis=joined_basis,
               meter=trials,bounded_lp=bounded_lp,compact=canon.compact)
    exec(compile(core,str(source),"exec"),env)
    env["solve"](o,selected,None)


def run(o):
    if o.mode=="inputs":
        o.work.mkdir(parents=True,exist_ok=True)
        return solve_inputs(o)
    original=canon.main
    def downstream(options):
        for key in ("history_log","expect","radial_degree","energy_angles","energy_modes","marker_angles","momenta",
                    "mark_limit","minimum_violation"):
            setattr(options,key,getattr(o,key))
        return solve_inputs(options)
    canon.main=downstream
    try:
        return canon.production(o)
    finally:
        canon.main=original


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest="mode",required=True)
    a=sub.add_parser("inputs")
    for key in ("collar","port","frozen","seed","core","overlay","work"):
        a.add_argument(key,type=Path)
    b=sub.add_parser("production")
    b.add_argument("work",type=Path)
    b.add_argument("--legacy-source",type=Path)
    b.add_argument("--frame-source",type=Path)
    for q in (a,b):
        q.add_argument("--history-log",type=Path,required=True)
        q.add_argument("--expect",required=True)
        q.add_argument("--continuation-steps",type=int,default=4)
        q.add_argument("--radial-degree",type=int,default=4)
        q.add_argument("--energy-angles",type=int,default=379)
        q.add_argument("--energy-modes",type=int,nargs="+",default=list(shape.DEFAULT_MODES))
        q.add_argument("--marker-angles",type=int,default=91)
        q.add_argument("--momenta",type=float,nargs="+",default=[0.,.22,-.22])
        q.add_argument("--mark-limit",type=int,default=4)
        q.add_argument("--minimum-violation",type=float,default=7.5e-7)
    run(parser.parse_args())
