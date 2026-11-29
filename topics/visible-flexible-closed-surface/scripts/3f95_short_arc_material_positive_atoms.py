#!/usr/bin/env python3
"""Positive finite angular coordinate atoms from the actual full-spectrum physical metric."""
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.integrate import cumulative_trapezoid


DEFINITION="positive-cardinal-fejer-material-controls-v1"


def coefficients(half):
    """Return derivative cosine coefficients k=1..N-1 of the positive cardinal interpolant."""
    all_values=np.concatenate((half,half[...,-2:0:-1]),axis=-1)
    n=all_values.shape[-1];freq=np.arange(1,n)
    d=np.fft.fft(all_values,axis=-1).real
    return 2*(1-freq/n)*d[...,1:]/d[...,:1]


def positive_floor(half,c):
    q=Fraction.from_float
    prior=min(1-sum((abs(q(float(x))) for x in row),Fraction()) for row in c)
    def ratio(h):
        a=list(map(lambda v:q(float(v)),h))
        n=2*len(a)-2;total=2*sum(a,Fraction())-a[0]-a[-1]
        return n*min(a)/total
    bound=min(prior,min(ratio(row) for row in half.reshape(-1,half.shape[-1])))
    return float(np.nextafter(float(bound),-np.inf))


def metric_samples(proj,stage,x,spans,n):
    L=proj.D[3]
    knots=np.r_[[0.]*5,np.linspace(0,1,spans+1),[1.]*5]
    full=np.array([knots[i+1:i+6].mean() for i in range(len(knots)-6)])
    t=np.r_[0.,full[3:-3],1.]
    u=np.arange(n//2+1)*2*np.pi/(3*n)
    speed=[];divergence=[]
    port=stage.ports;family=getattr(port,"family",None)
    caches=[];seen=set()
    for obj in (port,getattr(port,"raw",None),family,getattr(family,"goal",None)):
        for name in ("_full_lift","_full_left","left_fields","tables","native_tables"):
            d=getattr(obj,name,None)
            if isinstance(d,dict) and id(d) not in seen:seen.add(id(d));caches.append(d)
    dot=lambda a,b:np.einsum("...i,...i->...",a,b)
    for i in range(0,len(t),3):
        keys=[set(d) for d in caches]
        native=proj.design.Field(port,proj.D,t[i:i+3],u,*stage.space)
        V,U,B,D=[v.reshape(*native.shape,3) for v in native.jets(x,((1,0),(0,1),(1,1),(0,2)))]
        G=dot(U,U);F=dot(V,U)
        if G.min()<=1e-12:raise ValueError("Cannot seed lifts from a singular sampled circumference")
        speed.extend(np.sqrt(G+1e-16))
        divergence.extend((dot(B,U)+dot(V,D))/G-F*(2*dot(U,D))/G**2)
        for d,old in zip(caches,keys):
            for key in tuple(d):
                if key not in old:del d[key]
    speed=np.asarray(speed)[1:-1]
    forward=cumulative_trapezoid(np.asarray(divergence),L*t,axis=0,initial=0.)
    back=forward-forward[-1:]
    # The positive density proposals need no claim that this first
    # trapezoidal guess solves the characteristic equation. Accepted maps
    # are exactly specified by their positive binary sample tables.
    return np.stack((speed,1/speed,np.exp(np.clip(forward[1:-1],-3.,3.)),
                     np.exp(np.clip(back[1:-1],-3.,3.))),axis=1)


def fixture():
    h=np.array([1.,.79,1.2,.93,.76,1.4,1.03,.89,1.1])
    c=coefficients(h);k=np.arange(1,len(c)+1);u=np.linspace(-np.pi,np.pi,833)
    table=1+np.cos(u[:,None]*k)@c
    N=2*len(h)-2;v=np.r_[h,h[-2:0:-1]];z=np.arange(N)*2*np.pi/N
    # Evaluate the normalized squared-cardinal kernels through their finite
    # geometric series to include grid points without a removable 0/0.
    kernel=abs(np.exp(1j*(u[:,None]-z[None,:])[:,:,None]*np.arange(N)).mean(axis=-1))**2
    diff=float(abs(table-kernel@(v/v.mean())).max())
    if diff>2e-13 or table.min()<v.min()/v.mean()-2e-13:raise ArithmeticError(diff)
    return diff


def refine(proj,stage,x,old,steps,work,n=1024):
    if stage.frozen is None or steps<1 or n%2 or n//2<=old.shape[1]:raise ValueError("Invalid material source")
    work=Path(work);work.mkdir(parents=True,exist_ok=False)
    angular=proj.module("3f95_short_arc_material_angular_map")
    spec=proj.module("3f95_short_arc_frozen_spectral")
    spans,modes=old.shape[0]+1,old.shape[1]
    density=metric_samples(proj,stage,x,spans,n)
    if not np.isfinite(density).all() or density.min()<=0:raise ArithmeticError("Invalid exact positive angular input")
    lower=positive_floor(density,old)
    if lower<=0:raise ArithmeticError("No global inverse bound")
    base=np.zeros((spans-1,n-1));base[:,:modes]=old
    delta=coefficients(density)-base[:,None,:]
    lam=np.zeros(delta.shape[:2])
    target=proj.metric_id(stage.ports,*stage.frozen,"frozen")
    common=proj.design.arrsha(stage.fixed[1]);datas=proj.design.arrsha(density)
    source=proj.arc.hashfile(Path(__file__))
    tables=[]
    for m,g in zip((stage.train,stage.common),stage.fixed):
        l=angular.Lattice(m.t,m.u,spans,n-1,proj.D[3],proj.design.base.radial)
        V,U=[v.reshape(*m.shape,3) for v in m.jets(x,((1,0),(0,1)))]
        os=base@l.S.T;ou=base@l.C.T
        ds=delta@l.S.T;du=delta@l.C.T
        tables.append((l,V,U,g,os,ou,ds,du))
    def sample(c):
        ans=[]
        for l,V,U,g,os,ou,ds,du in tables:
            bs=l.Rs@(os+np.einsum("ij,iju->iu",c,ds))
            bu=l.R@(ou+np.einsum("ij,iju->iu",c,du))
            vn,un=angular.new_jets(V,U,bs,bu)
            eig=spec.spectral(vn,un,g)
            ans.append((max(float(z[0].max()) for z in eig),eig,un,bs,1+bu))
        return ans
    obs=sample(lam)
    def archive(i,branch):
        for w in lam:
            if np.any(w<0) or sum(map(lambda a:Fraction.from_float(float(a)),w),Fraction())>1:
                raise ArithmeticError("Actual binary mixture weights failed the exact simplex test")
        field=proj.design.save_field(work,"fejer-%03d"%i,x=x,old_normalized_angular_coefficients=old,
            atom_mix=lam,positive_even_half_samples=density,radial_breaks=np.linspace(0,1,spans+1),
            source_space=stage.space,angular_cardinality=n,physical=proj.D,donor=stage.ports.payload_sha,
            incoming=float(getattr(stage.ports,"incoming_cut",stage.ports.analytic["s"][-1])),
            rotation=float(getattr(stage.ports.raw,"delta",0.)),native_base=hasattr(stage.ports,"sigma"),
            target_sha=target,common_target_sha=common,global_derivative_lower=lower,
            representation=DEFINITION,checker_sha=source)
        row=dict(step=i,field_sha=field["sha"],target_sha=target,common_target_sha=common,
                 physical_coefficients=proj.design.arrsha(x),atom_source=datas,mix=proj.design.arrsha(lam),
                 peaks=[z[0] for z in obs],global_derivative_lower=lower,branch=branch)
        with (work/"steps.jsonl").open("ab") as out:out.write(proj.canonical(row)+b"\n")
        proj.emit("positive_fejer_material",**row)
        return row
    row=archive(0,dict(exact_cardinal_fixture=fixture()))
    nv=lam.size;sumrows=np.zeros((len(lam),nv+1))
    for i in range(len(lam)):sumrows[i,i*lam.shape[1]:(i+1)*lam.shape[1]]=1
    for step in range(1,steps+1):
        accepted=False
        for trust in (.8,.25,.07,.02):
            pool={};d=np.zeros_like(lam)
            for _ in range(5):
                trial=sample(lam+d)
                for j,(tab,ob,reference) in enumerate(zip(tables,trial,obs)):
                    l,V,U,g,os,ou,ds,du=tab
                    peak,eig,un,bs,h=ob
                    for branch,(v,p,q) in enumerate(eig):
                        for it,iu in angular.hotspots(v,24):
                            rawq=(q[it,iu]-bs[it,iu]*p[it,iu])/h[it,iu]
                            a1=-float(p[it,iu]@un[it,iu]);a2=-float(rawq@un[it,iu])
                            jac=a1*l.Rs[it,:,None]*ds[:,:,iu]+a2*l.R[it,:,None]*du[:,:,iu]
                            # Supporting tangent is used only as a proposal;
                            # all accepted Gram values use the nonlinear chart.
                            pool[j,branch,it,iu]=(jac.ravel()/reference[0],
                                float((np.sum(jac*d)-v[it,iu])/reference[0]))
                A=np.r_[np.column_stack((np.stack([x[0] for x in pool.values()]),-np.ones(len(pool)))),sumrows]
                b=np.r_[[v[1] for v in pool.values()],1.-lam.sum(1)]
                bounds=[(max(-v,-trust),min(1-v,trust)) for v in lam.ravel()]+[(0.,1.001)]
                result=linprog(np.r_[np.zeros(nv),1.],A_ub=A,b_ub=b,bounds=bounds,method="highs")
                if not result.success:break
                d=result.x[:-1].reshape(lam.shape)
                for alpha in (1.,.5,.25,.125,.0625,.03125,.015625):
                    y=np.maximum(0.,lam+alpha*d)
                    # Keep an exact binary simplex. The 2^-43 reserve pays
                    # every summation rounding error in these four columns.
                    y/=np.maximum(1.,y.sum(1)/(1.-2**-43))[:,None]
                    new=sample(y)
                    if all(a[0]<b[0] for a,b in zip(new,obs)):
                        lam,obs=y,new;row=archive(step,dict(alpha=alpha,trust=trust));accepted=True;break
                if accepted:break
            if accepted:break
        if not accepted:break
    eff=base+np.einsum("ij,ijk->ik",lam,delta)
    fixed=angular.canonical_probe(proj,stage,x,eff,spans,n-1)
    proj.emit("positive_fejer_selected",selected=row,same_material=fixed)
    return lam,row
