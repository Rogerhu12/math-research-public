#!/usr/bin/env python3
"""Refine one fixed metric by moving the true surface and its angular material chart together."""
from pathlib import Path

import numpy as np
from scipy.linalg import cholesky_banded,cho_solve_banded,LinAlgError


def proposed_jets(V,U,bs,h,dV,dU,dbs,dbu):
    un=U/h[...,None]
    dun=(dU-un*dbu[...,None])/h[...,None]
    return dV-bs[...,None]*dun-un*dbs[...,None],dun


def covectors(p,q,un,bs,h):
    raw_u=(q-bs*p)/h
    return p,raw_u,-float(p@un),-float(raw_u@un)


def fixture():
    rng=np.random.default_rng(211737)
    V,U,dV,dU,p,q=rng.normal(size=(6,3))
    bs,h,ds,du=.19,.91,-.042,.03
    rawp,rawq,g1,g2=covectors(p,q,U/h,bs,h)
    actual=rawp@dV+rawq@dU+g1*ds+g2*du
    step=1e-25j
    un=(U+step*dU)/(h+step*du)
    vn=V+step*dV-(bs+step*ds)*un
    exact=(p@vn+q@un).imag/step.imag
    if abs(actual-exact)>4e-14:raise ArithmeticError((actual,exact))
    return float(abs(actual-exact))


def inverse_metric(band,model,x,g,opts,lattice,mu):
    H,_,_=band.normal_system(model,x,g,opts)
    nx=len(x)
    scale=1/np.sqrt(np.maximum(H[0],1e-10))
    for k in range(len(H)):
        H[k,:nx-k]*=scale[k:]*scale[:nx-k]
    H[0]+=mu
    factor=cholesky_banded(H,lower=True,overwrite_ab=True,check_finite=False)
    rs=np.sum(lattice.Rs*lattice.Rs,axis=0);s=np.sum(lattice.S*lattice.S,axis=0)
    r=np.sum(lattice.R*lattice.R,axis=0);u=np.sum(lattice.C*lattice.C,axis=0)
    diagonal=(rs[:,None]*s[None,:]+r[:,None]*u[None,:]).ravel()
    chart=1/np.maximum(diagonal*(1+mu),1e-8)
    def apply(A):
        xcols=cho_solve_banded((factor,True),scale[:,None]*A[:nx],check_finite=False)
        return np.vstack((scale[:,None]*xcols,chart[:,None]*A[nx:]))
    return apply


def projection(geo,inv,pool):
    matrix=np.stack([pair[0] for pair in pool.values()])
    rhs=-np.array([pair[1] for pair in pool.values()])
    active=np.any(matrix!=0,axis=1)
    if np.max(rhs[~active],initial=0.)>2e-8:raise ValueError("An immutable two-jet rim blocks this trial goal")
    matrix,rhs=matrix[active],rhs[active]
    if np.max(rhs,initial=0.)<=0:return np.zeros(matrix.shape[1])
    z=inv(matrix.T);normal=matrix@z
    normal=(normal+normal.T)/2
    diag=np.sqrt(normal.diagonal())
    if not np.isfinite(diag).all() or np.any(diag<=0):raise ArithmeticError("Invalid coupled dual")
    lam,_,_=geo.dual_coordinate(normal/diag[:,None]/diag[None,:],rhs/diag,3e-8,1400)
    return -z@(lam/diag)


def transformed(spec,angular,models,lattices,x,c,targets):
    result=[]
    for m,l,g in zip(models,lattices,targets):
        V,U=[z.reshape(*m.shape,3) for z in m.jets(x,((1,0),(0,1)))]
        _,bs,bu=l.jets(c)
        v,u=angular.new_jets(V,U,bs,bu)
        spectral=spec.spectral(v,u,g)
        result.append(dict(V=V,U=U,v=v,u=u,bs=bs,h=1+bu,
                           peak=max(float(z[0].max()) for z in spectral),spectral=spectral,
                           area=float(np.linalg.norm(np.cross(v,u),axis=-1).min())))
    return result


def add_cuts(spec,geo,models,lattices,frames,targets,goals,dx,dc,pool,top):
    for j,(m,l,f,g,goal) in enumerate(zip(models,lattices,frames,targets,goals)):
        _,ds,du=l.jets(dc)
        dv,du0=proposed_jets(f["V"],f["U"],f["bs"],f["h"],
             spec.velocity(m,(1,0),dx),spec.velocity(m,(0,1),dx),ds,du)
        def put(token,i,k,p,q,rhs):
            p,b,a1,a2=covectors(p,q,f["u"][i,k],f["bs"][i,k],f["h"][i,k])
            R,A=m.factors[1,0];T,B=m.factors[0,1]
            row=(R[i,:,None]*(p@A[k])[None,:]+T[i,:,None]*(b@B[k])[None,:]).ravel()
            pool[(j,token,i,k)]=(np.r_[row,l.row(i,k,a1,a2)],rhs)
        for k,(value,p,q) in enumerate(f["spectral"]):
            predicted=value+geo.product(p,dv)+geo.product(q,du0)
            for i,h in set(geo.sites(value,top)+geo.sites(predicted,top)):
                if max(value[i,h],predicted[i,h])>=.8*goal:
                    put(("branch",k),i,h,p[i,h],q[i,h],goal-value[i,h])
        for side,i,h,stamp,p,q,rhs in spec.stretch_separators(geo,m,f["polar"],g,dv,du0,goal,top):
            put(("stretch",side,stamp),i,h,p,q,rhs)


def refine(proj,stage,x,c,steps,work,top=3):
    """x and c together define every retained map. The frozen target and cap stay fixed."""
    if stage.frozen is None or steps<1 or top<1:raise ValueError("A frozen target is required")
    work=Path(work);work.mkdir(parents=True,exist_ok=False)
    geo,design=proj.geo,proj.design
    spec=proj.module("3f95_short_arc_frozen_spectral")
    angular=proj.module("3f95_short_arc_material_angular_map")
    spans,modes=c.shape[0]+1,c.shape[1]
    models=(stage.train,stage.common)
    lattices=[angular.Lattice(m.t,m.u,spans,modes,proj.D[3],design.base.radial) for m in models]
    targets=stage.fixed
    target=proj.metric_id(stage.ports,*stage.frozen,"frozen")
    target_grid=design.arrsha(targets[1]);source=proj.arc.hashfile(Path(__file__))
    x=x.copy();c=c.copy()
    if angular.positivity(c)>=.85:raise ValueError("Initial angular chart requires a genuine global inverse margin")
    frames=transformed(spec,angular,models,lattices,x,c,targets)
    shape=[design.observe(m,x,g,stage.cap) for m,g in zip(models,targets)]
    if min(f["area"] for f in frames)<geo.LIMITS["area"]:raise ValueError("Material area margin failed")
    if not all(geo.sample_feasible(o) for o in shape):raise ValueError("Original physical shape failed a fixed geometry gate")
    def save(step,details):
        jac=angular.positivity(c)
        packet=design.save_field(work,"coupled-%03d"%step,x=x,normalized_angular_coefficients=c,
            radial_breaks=np.linspace(0,1,spans+1),angular_modes=3*np.arange(1,modes+1),
            source_space=stage.space,physical=proj.D,donor=stage.ports.payload_sha,
            native_base=hasattr(stage.ports,"sigma"),incoming=float(getattr(stage.ports,"incoming_cut",stage.ports.analytic["s"][-1])),
            rotation=float(getattr(stage.ports.raw,"delta",0.)),target_sha=target,common_target_sha=target_grid,
            checker_sha=source,derivative_norm_upper=jac,material_representation=angular.DEFINITION)
        row=dict(step=step,field_sha=packet["sha"],coefficient_sha=design.arrsha(x),
                 chart_sha=design.arrsha(c),target_sha=target,common_target_sha=target_grid,
                 sampled_peaks=[f["peak"] for f in frames],material_area=[f["area"] for f in frames],
                 derivative_norm_upper=jac,
                 raw_physical_geometry=[{k:float(o[k]) for k in ("norm","mixed","support","k","area")} for o in shape],
                 details=details)
        with (work/"steps.jsonl").open("ab") as out:out.write(proj.canonical(row)+b"\n")
        proj.emit("coupled_material_physical_field",**row)
        return row
    row=save(0,dict(complex_step_covector=fixture()))
    mu=.003
    for it in range(1,steps+1):
        accepted=False
        geometry=geo.prepare(proj.band,models,x)
        for f,g in zip(frames,targets):f["polar"]=spec.polar_columns(f["v"],f["u"],g)
        try:inv=inverse_metric(proj.band,models[0],x,targets[0],proj.OPTIONS,lattices[0],mu)
        except (ArithmeticError,ValueError,LinAlgError):break
        for rate in (.03,.012,.005,.0015,.0004,.0001):
            dx=np.zeros_like(x);dc=np.zeros_like(c);pool={}
            old=[f["peak"] for f in frames]
            goals=[(1-rate)*v for v in old]
            try:
                for _ in range(3):
                    A,b,sites=geo.cuts(geometry,dx,top)
                    for a,bound,site in zip(A,b,sites):pool[("geo",*site)]=(np.r_[a,np.zeros(c.size)],bound)
                    add_cuts(spec,geo,models,lattices,frames,targets,goals,dx,dc,pool,top)
                    direction=projection(geo,inv,pool)
                    dx,dc=direction[:len(x)],direction[len(x):].reshape(c.shape)
            except (ArithmeticError,ValueError,LinAlgError):continue
            for alpha in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
                y=x+alpha*dx;d=c+alpha*dc
                if np.max(np.sum(abs(d),axis=1))>=.80:continue
                trial=transformed(spec,angular,models,lattices,y,d,targets)
                if any(new["peak"]>=prev or new["area"]<geo.LIMITS["area"] for new,prev in zip(trial,old)):continue
                phys=[design.observe(m,y,g,stage.cap) for m,g in zip(models,targets)]
                if not all(geo.sample_feasible(o) for o in phys):continue
                x,c,frames,shape=y,d,trial,phys
                row=save(it,dict(rate=rate,alpha=alpha,cuts=len(pool),old=old,mu=mu))
                accepted=True;break
            if accepted:break
        if not accepted:break
        mu=max(.00005,mu*.8)
    canonical=angular.canonical_probe(proj,stage,x,c,spans,modes)
    proj.emit("coupled_material_physical_selected",selected=row,same_material_probe=canonical)
    return x,c,row
