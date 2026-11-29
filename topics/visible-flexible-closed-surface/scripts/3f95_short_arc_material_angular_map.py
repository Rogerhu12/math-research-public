#!/usr/bin/env python3
"""A true boundary-two-jet identity material diffeomorphism of a fixed physical bridge."""
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.linalg import solve
from scipy.optimize import linprog

HERE=Path(__file__).resolve().parent
DEFINITION="inverse-angular-material-map-same-physical-image-v1"


class Lattice:
    """Store c=k*b_mode. Its exact row-l1 bound controls the entire Jacobian."""
    def __init__(self,t,u,spans,modes,L,radial):
        self.t,self.u=t,u
        self.R=radial(t,spans,0)
        self.Rs=radial(t,spans,1)/L
        self.k=3*np.arange(1,modes+1,dtype=float)
        self.S=np.sin(u[:,None]*self.k)/self.k
        self.C=np.cos(u[:,None]*self.k)

    def jets(self,c):
        return self.R@c@self.S.T,self.Rs@c@self.S.T,self.R@c@self.C.T

    def row(self,i,j,ps,pu):
        return (ps*self.Rs[i,:,None]*self.S[j]+pu*self.R[i,:,None]*self.C[j]).ravel()


def positivity(c):
    # Exact rational norm of the raw binary64 coefficient archive. B-spline
    # positivity & subpartition of unity give 1+b_u >= 1-this over all t,u.
    r=max(sum((abs(Fraction.from_float(float(x))) for x in row),Fraction()) for row in c)
    return np.nextafter(float(r),np.inf)


def product(a,b):
    return np.einsum("...k,...k->...",a,b)


def new_jets(V,U,bs,bu):
    p=1+bu
    if p.min()<=0:raise ArithmeticError("Material angular orientation failed")
    unew=U/p[...,None]
    return V-bs[...,None]*unew,unew


def observations(tables,c,spectral):
    answer=[]
    for lattice,V,U,g in tables:
        b,bs,bu=lattice.jets(c)
        vn,un=new_jets(V,U,bs,bu)
        eig=spectral(vn,un,g)
        peaks=[float(z[0].max()) for z in eig]
        answer.append(dict(peak=max(peaks),eig=eig,bs=bs,p=1+bu,Unew=un))
    return answer


def least_squares(tables):
    H=None;gradient=None
    for l,V,U,g in tables:
        e,w=g.T;E=product(V,V);F=product(V,U);G=product(U,U)
        # The exact pointwise one-form needed to eliminate F and angular error.
        want_s=F/np.sqrt(G*w[:,None]);want_u=np.sqrt(G/w[:,None])-1
        ws=w/e
        hs=np.kron(l.Rs.T@(ws[:,None]*l.Rs),l.S.T@l.S)
        hu=np.kron(4*l.R.T@l.R,l.C.T@l.C)
        rhs=l.Rs.T@(ws[:,None]*want_s)@l.S+4*l.R.T@want_u@l.C
        weight=1/(len(l.t)*len(l.u))
        H=weight*(hs+hu) if H is None else H+weight*(hs+hu)
        gradient=weight*rhs if gradient is None else gradient+weight*rhs
    H.flat[::len(H)+1]+=2e-10*max(1.,np.max(H.diagonal()))
    return solve(H,gradient.ravel(),assume_a="pos").reshape(gradient.shape)


def hotspots(value,n):
    count=min(n,value.size)
    flat=np.argpartition(value.ravel(),value.size-count)[-count:]
    # Also keep one from each radial band and angular sector.
    choices=set(map(int,flat))
    nr,nu=value.shape
    for rid in np.array_split(np.arange(nr),min(14,nr)):
        for uid in np.array_split(np.arange(nu),min(5,nu)):
            a,b=np.unravel_index(np.argmax(value[np.ix_(rid,uid)]),(len(rid),len(uid)))
            choices.add(int(rid[a]*nu+uid[b]))
    return [divmod(k,nu) for k in sorted(choices)]


def constraints(tables,obs,reference,step,sample,pool,tag):
    dx=step.ravel()
    for n,((l,_,_,_),o,old) in enumerate(zip(tables,obs,reference)):
        for branch,(values,p,q) in enumerate(o["eig"]):
            for i,j in hotspots(values,sample):
                if values[i,j]<.60*old:continue
                u=o["Unew"][i,j]
                ps=-float(p[i,j]@u)
                pu=float((p[i,j]*o["bs"][i,j]-q[i,j])@u)/o["p"][i,j]
                row=l.row(i,j,ps,pu)/old
                rhs=float(row@dx-values[i,j]/old)
                pool[n,branch,i,j,tag]=(row,rhs)


def canonical_probe(proj,stage,x,c,spans,modes):
    design=proj.design;L=proj.D[3];t0=stage.common.t
    rows=np.unique([int(np.argmin(abs(t0-h))) for h in (0.,.035,.082,.115,.14,.165,.19,.26,.42,.64,.86,1.)])
    u=np.unique(np.r_[0,np.pi/3,(np.arange(101)+.413)*np.pi/303,stage.ports.u0,stage.ports.u0+stage.ports.w])
    old_peak=new_peak=inverse_error=0.
    for ii in rows:
        t=t0[ii:ii+1]
        center=Lattice(t,u,spans,modes,L,design.base.radial)
        a=(center.R@c).ravel()
        bangle=lambda w:np.sin(w[:,None]*center.k)@(a/center.k)
        left=np.zeros_like(u);right=np.full_like(u,np.pi/3)
        for j in range(58):
            mid=(left+right)/2
            mask=mid+bangle(mid)<u
            left=np.where(mask,mid,left);right=np.where(mask,right,mid)
        w=(left+right)/2
        inverse_error=max(inverse_error,float(np.max(abs(w+bangle(w)-u))))
        both=np.r_[u,w]
        model=design.Field(stage.ports,proj.D,t,both,*stage.space)
        V,U=[v.reshape(1,len(both),3) for v in model.jets(x,((1,0),(0,1)))]
        moved=Lattice(t,w,spans,modes,L,design.base.radial)
        _,bs,bu=moved.jets(c)
        vn,un=new_jets(V[:,len(u):],U[:,len(u):],bs,bu)
        g=stage.fixed[1][ii:ii+1]
        def op(v,u):
            e,g0=g[0];a=product(v,v)/e-1;b=product(v,u)/np.sqrt(e*g0);d=product(u,u)/g0-1
            return float((abs(a+d)/2+np.hypot((a-d)/2,b)).max())
        old_peak=max(old_peak,op(V[:,:len(u)],U[:,:len(u)]));new_peak=max(new_peak,op(vn,un))
    if inverse_error>2e-13:raise ArithmeticError(("Canonical material inverse did not close",inverse_error))
    return dict(radial=len(rows),angles=len(u),same_material_old=old_peak,
                same_material_new=new_peak,inverse_residual=inverse_error)


def refine(proj,stage,x,steps,work,spans=24,modes=22):
    if stage.frozen is None or min(steps,spans,modes)<1:
        raise ValueError("An actual frozen metric and positive material-space dimensions are required")
    design=proj.design
    spectral=proj.module("3f95_short_arc_frozen_spectral").spectral
    work=Path(work);work.mkdir(parents=True,exist_ok=False)
    tables=[]
    for model,g in zip((stage.train,stage.common),stage.fixed):
        V,U=[v.reshape(*model.shape,3) for v in model.jets(x,((1,0),(0,1)))]
        lattice=Lattice(model.t,model.u,spans,modes,proj.D[3],design.base.radial)
        tables.append((lattice,V,U,g))
    target=proj.metric_id(stage.ports,*stage.frozen,"frozen")
    common_sha=design.arrsha(stage.fixed[1])
    c=np.zeros((spans-1,modes))
    obs=observations(tables,c,spectral)
    initial=[o["peak"] for o in obs]
    floor=[]
    for l,V,U,g in tables:
        E,F,G=product(V,V),product(V,U),product(U,U)
        floor.append(float(abs((E-F*F/G)/g[:,0,None]-1).max()))
    proj.emit("physical_material_warp_start",target=target,common_target=common_sha,
              unchanged_physical_coefficients=design.arrsha(x),old_peaks=initial,
              angular_schur_floor=floor,shape=[spans,modes])
    idargs=dict(physical=proj.D,source_space=stage.space,donor=stage.ports.payload_sha,
        incoming=float(getattr(stage.ports,"incoming_cut",stage.ports.analytic["s"][-1])),
        rotation=float(getattr(stage.ports.raw,"delta",0.)),native_base=hasattr(stage.ports,"sigma"),
        source_coefficients=design.arrsha(x),target_sha=target,
        common_target_sha=common_sha,material_representation=DEFINITION,
        checker_sha=proj.arc.hashfile(Path(__file__)))
    def save(j,c,obs,branch):
        upper=positivity(c)
        if upper>=1:raise ArithmeticError("Global material Jacobian lower bound failed")
        packet=design.save_field(work,"actual-material-%03d"%j,x=x,normalized_angular_coefficients=c,
            radial_breaks=np.linspace(0,1,spans+1),angular_modes=3*np.arange(1,modes+1),
            derivative_norm_upper=upper,**idargs)
        row=dict(step=j,field_sha=packet["sha"],target_sha=target,common_target_sha=common_sha,
            training=obs[0]["peak"],common=obs[1]["peak"],derivative_norm_upper=upper,branch=branch)
        with (work/"steps.jsonl").open("ab") as f:f.write(proj.canonical(row)+b"\n")
        proj.emit("physical_material_warp_field",**row)
        return row
    row=save(0,c,obs,"exact_original_material")
    def try_step(delta,obs,c):
        for alpha in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
            y=c+alpha*delta
            if np.max(np.sum(abs(y),axis=1))>.70:continue
            new=observations(tables,y,spectral)
            if all(v["peak"]<q["peak"] for v,q in zip(new,obs)):
                return y,new
        return None
    used=0
    least=try_step(least_squares(tables),obs,c)
    if least:
        c,obs=least;used+=1;row=save(used,c,obs,"true_pullback_after_one_form_fit")
    while used<steps and min(v["peak"] for v in obs)>1e-14:
        old=[z["peak"] for z in obs];accepted=False
        for trust in (.004,.0015,.0005,.00015):
            pool={};zero=np.zeros_like(c)
            constraints(tables,obs,old,zero,24,pool,0)
            for exchange in range(5):
                if not pool:break
                Ar=np.stack([v[0] for v in pool.values()]);b=np.asarray([v[1] for v in pool.values()])
                Ar=np.column_stack((Ar,-np.ones(len(Ar))))
                sol=linprog(np.r_[np.zeros(c.size),1.],A_ub=Ar,b_ub=b,
                            bounds=[(-trust,trust)]*c.size+[(0.,1.00001)],method="highs")
                if not sol.success:break
                d=sol.x[:-1].reshape(c.shape)
                yes=try_step(d,obs,c)
                if yes:
                    c,obs=yes;used+=1;row=save(used,c,obs,"true_pullback_after_minimax")
                    accepted=True;break
                trial=observations(tables,c+d,spectral)
                constraints(tables,trial,old,d,24,pool,exchange+1)
            if accepted:break
        if not accepted:break
    probe=canonical_probe(proj,stage,x,c,spans,modes)
    proj.emit("physical_material_warp_selected",target=target,old_peaks=initial,selected=row,
              angular_schur_floor=floor,canonical_material=probe,
              proof="B-spline subpartition and c row-l1 give an all-material global angular diffeomorphism")
    import os
    fejer_steps=int(os.environ.get("ASTRA_FIXED_MATERIAL_FEJER_STEPS","0"))
    if fejer_steps<0:raise ValueError("Positive angular step count must be nonnegative")
    if fejer_steps:
        atom=proj.module("3f95_short_arc_material_positive_atoms")
        atom.refine(proj,stage,x,c,fejer_steps,work/"fejer",
                    n=int(os.environ.get("ASTRA_FIXED_MATERIAL_FEJER_N","1024")))
    coupled_steps=int(os.environ.get("ASTRA_FIXED_MATERIAL_COUPLED_STEPS","0"))
    if coupled_steps<0:raise ValueError("Coupled material step count must be nonnegative")
    if coupled_steps:
        coupled=proj.module("3f95_short_arc_material_coupled_shape")
        coupled.refine(proj,stage,x,c,coupled_steps,work/"coupled-shape")
    return c,row,probe
