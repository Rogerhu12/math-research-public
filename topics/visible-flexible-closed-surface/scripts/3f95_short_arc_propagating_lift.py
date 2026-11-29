#!/usr/bin/env python3
"""Add true incoming Fourier propagation directions to an already frozen bridge."""
import copy
import json
import os
from pathlib import Path

import numpy as np
from scipy.linalg import LinAlgError

HERE=Path(__file__).resolve().parent
KEYS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
# real decay, characteristic frequency, first included angular mode
SPECS=((.12,0.,13),(.28,.72,13),(.24,1.4,13),(.85,1.4,13),
       (1.3,0.,13),(.14,.95,94))
GAMMA_WAVES=((3,17,.026),(4,10,.050))
DEFINITION="actual-inlet-compensated-complex-rate-lifts-v1"


def factor(H,t,L,coef,freq,beta,omega):
    z=(beta+1j*omega)*L*np.maximum(freq-12,0)
    P,V,A=coef
    start=np.stack((P,L*V+z*P,L*L*A+2*z*L*V+z*z*P))
    h=[h[:,:3]@start for h in H]
    ex=np.exp(-t[:,None]*z)
    return [np.real(ex*h[0]),np.real(ex*(h[1]-z*h[0]))/L,
            np.real(ex*(h[2]-2*z*h[1]+z*z*h[0]))/L**2]


def gamma_columns(ports,t,u,L):
    """Actual cylindrical Cartesian derivatives of paired rotated material shifts."""
    curve=ports.curve(u)
    result=[]
    for p,q,du in GAMMA_WAVES:
        c=(p+q)**(p+q)/(p**p*q**q)
        h=1-t
        values=(t**p*h**q,
                p*t**(p-1)*h**q-q*t**p*h**(q-1),
                p*(p-1)*t**(p-2)*h**q-2*p*q*t**(p-1)*h**(q-1)+q*(q-1)*t**p*h**(q-2))
        diff=(ports.curve(u+du)+ports.curve(u-du))/2-curve
        result.append([c/L**a*values[a][:,None,None]*diff[b][None,:,:] for a,b in KEYS])
    return result


def atom_tables(ports,model,L,base,with_gamma):
    n=len(SPECS)+(len(GAMMA_WAVES) if with_gamma else 0)
    t,u=model.t,model.u
    H=[base.upper.polynomials(t,a) for a in range(3)]
    raw=ports.raw
    freq=np.asarray([k for _,k in raw.modes],int)
    # Each column contains all nonzero prescribed channels above its threshold.
    active=np.flatnonzero(freq>12)
    out=[np.zeros((*model.shape,3,n)) for key in KEYS]
    for first in range(0,len(active),192):
        ids=active[first:first+192]
        modes=[raw.modes[j] for j in ids]
        angular=[base.angular(modes,u,b) for b in range(3)]
        coeff=raw.left_coef[:,ids]
        ref=factor(H,t,L,coeff,freq[ids],.6,0.)
        for col,(beta,omega,lo) in enumerate(SPECS):
            keep=freq[ids]>=lo
            if not keep.any():continue
            trial=factor(H,t,L,coeff,freq[ids],beta,omega)
            for ix,(a,b) in enumerate(KEYS):
                # Only at true two-jet rims, enforce the exact cancellations.
                diff=(trial[a]-ref[a])*keep[None,:]
                diff[(t==0)|(t==1)]=0.
                out[ix][:,:,:,col]+=np.einsum("tk,uck->tuc",diff,angular[b],optimize=True)
    if with_gamma:
        for j,columns in enumerate(gamma_columns(ports,t,u,L),len(SPECS)):
            for k,value in enumerate(columns):out[k][:,:,:,j]=value
    return out


def put(model,base,columns,coeff):
    if not np.any(coeff):
        model.base=base
    else:
        model.base={key:base[key]+np.einsum("tucp,p->tuc",col,coeff,optimize=True).reshape(-1,3)
                    for key,col in zip(KEYS,columns)}


def check_columns(tables,models,L):
    # Differentiate the actual nonpolynomial Cartesian field in its open t
    # coordinate elsewhere in self_test. Check all actual omitted two jets here.
    if min(L,len(tables))<=0:raise ValueError("Empty propagation model")
    for cols,model in zip(tables,models):
        ends=(model.t==0)|(model.t==1)
        if not ends.any() or any(np.any(v[ends]!=0) for v in cols):
            raise ArithmeticError("A propagation column changed a common physical two-jet rim")
    return [max(float(abs(col).max()) for col in cols) for cols in tables]


def self_test(base):
    rng=np.random.default_rng(481735)
    coef=rng.normal(size=(3,5))
    freq=np.array([18,27,42,102,207])
    L=.39;x=np.array([.029,.183,.351,.618,.91]);eps=3e-6
    def jets(t):
        h=[base.upper.polynomials(t,a) for a in range(3)]
        return factor(h,t,L,coef,freq,.28,.72)
    c=jets(x);p=jets(x+eps);m=jets(x-eps)
    rel=[float(np.max(abs((p[i]-m[i])/(2*eps*L)-c[i+1]))/max(1.,np.max(abs(c[i+1])))) for i in (0,1)]
    ends=jets(np.array([0.,1.]))
    endpoint=max(float(abs(v[1]).max()) for v in ends)
    left=max(float(abs(v[0]-coef[j]).max()) for j,v in enumerate(ends))
    if max(rel)>2e-6 or endpoint>1e-10 or left>1e-10:
        raise ArithmeticError(("Compensated waves did not reproduce their material jets",rel,endpoint,left))
    return dict(radial_relative=rel,left=left,right=endpoint)


def refine(proj,stage,x,steps,top,work):
    """Refine the same radial g. The returned NPZ stores spline and wave coefficients together."""
    if stage.frozen is None or steps<1 or top<1:
        raise ValueError("An actual fixed-target stage and positive search limits are required")
    work=Path(work);work.mkdir(parents=True,exist_ok=False)
    design,geo,band=proj.design,proj.geo,proj.band
    joint=proj.module("3f95_short_arc_placement_schur")
    spec=proj.module("3f95_short_arc_frozen_spectral")
    models=[copy.copy(stage.train),copy.copy(stage.common)]
    base=[m.base for m in models]
    target=stage.fixed
    tid=proj.metric_id(stage.ports,*stage.frozen,"frozen")
    gsha=[design.arrsha(g) for g in target]
    L=proj.D[3]
    with_gamma=os.environ.get("ASTRA_FIXED_PROPAGATION_GAMMA","0")=="1"
    style=os.environ.get("ASTRA_FIXED_PROPAGATION_STYLE","inlet")
    if style not in ("inlet","normal","combined"):raise ValueError("Unknown physical correction family")
    normal=None
    if style!="inlet":
        module=proj.module("3f95_short_arc_normal_metric_atoms")
        normal=module.Atoms(proj,stage,x,work,
             spans=int(os.environ.get("ASTRA_FIXED_NORMAL_SPANS","36")),
             n=int(os.environ.get("ASTRA_FIXED_NORMAL_N","512")))
        proj.emit("fixed_actual_normal_bank",packet=normal.archive,source=normal.source,
                  high_harmonic_amplitudes=normal.amplitudes,first_new_harmonic=stage.space[1]+1)
    cols=[]
    for m in models:
        radial=atom_tables(stage.ports,m,L,design.base,with_gamma) if style!="normal" else None
        physical=normal.tables(m,design.base) if normal is not None else None
        cols.append(radial if physical is None else physical if radial is None else
                    [np.concatenate((a,b),axis=-1) for a,b in zip(radial,physical)])
    source=proj.arc.hashfile(Path(__file__))
    atom=np.zeros(cols[0][0].shape[-1]);x=x.copy()
    obs=[design.observe(m,x,g,stage.cap) for m,g in zip(models,target)]
    if not all(geo.sample_feasible(z) for z in obs):
        raise ValueError("Need a feasible physical fixed-target field for a same-g successor")
    proj.emit("fixed_propagation_source",target=tid,sources=check_columns(cols,models,L),
              true_donor=stage.ports.payload_sha,space=stage.space,fixture=self_test(design.base))
    def record(step,y,weights,ob,action,extra):
        packet=design.save_field(work,"field-%03d"%step,x=y,propagation=weights,
            space=stage.space,rates=np.asarray(SPECS if style!="normal" else []),
            gamma_windows=np.asarray(GAMMA_WAVES if with_gamma and style!="normal" else []),
            physical_bank=style,normal_archive=normal.archive if normal is not None else "",
            target_sha=tid,physical=proj.D,
            train_metric=gsha[0],common_metric=gsha[1],donor=stage.ports.payload_sha,
            incoming=getattr(stage.ports,"incoming_cut",float(stage.ports.analytic["s"][-1])),
            rotation=float(getattr(stage.ports.raw,"delta",0.)),representation=DEFINITION if style=="inlet" else "actual-bridge-physical-correction-bank-v1",
            native_base=hasattr(stage.ports,"sigma"),source_sha=source)
        row=dict(step=step,field_sha=packet["sha"],target_sha=tid,common_target_sha=gsha[1],
            training=proj.compact(ob[0]),common=proj.compact(ob[1]),coefficients=weights.tolist(),
            coefficient_sha=design.arrsha(y),action=action,details=extra)
        with (work/"steps.jsonl").open("ab") as fd:
            fd.write(proj.canonical(row)+b"\n")
        proj.emit("fixed_propagation_field",**row)
        return row
    row=record(0,x,atom,obs,"exact_prior_subspace",{})
    mu=.002
    for it in range(1,steps+1):
        H,B,P,grad,w=joint.assemble(band,models[0],x,target[0],proj.OPTIONS,cols[0],fixed_metric=True)
        old=max(o["gram"] for o in obs)
        geom=geo.prepare(band,models,x)
        spectra=[spec.field_tables(m,x,g) for m,g in zip(models,target)]
        accepted=False
        for attempt,rate in enumerate((.035,.012,.004,.001,.00025,.00006)):
            walls=[]
            for index,((m,fields),table) in enumerate(zip(geom,spectra)):
                goal=min((1-rate)*old,(1-.25*rate)*obs[index]["gram"])
                extra=[("wave-eigen-%d"%j,val,goal,{1:p,2:q}) for j,(val,p,q) in enumerate(table)]
                walls.append((m,list(fields)+extra))
            try:
                # A small objective component gives the exchange set a second
                # genuine predicted field, besides the current peak sites.
                dx,info=joint.project_system(H,B,P,grad*.05,mu,walls,cols,atom,
                    -2.5*np.ones(len(atom)),2.5*np.ones(len(atom)),top=top)
            except (ArithmeticError,ValueError,LinAlgError):
                mu=min(1e6,4*mu);continue
            if not np.isfinite(dx).all():
                mu=min(1e6,4*mu);continue
            for alpha in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
                yy=x+alpha*dx[:-len(atom)]
                aa=atom+alpha*dx[-len(atom):]
                if np.max(abs(aa))>2.5+1e-8:continue
                trial=[]
                for m,b,c,g,old_o in zip(models,base,cols,target,obs):
                    put(m,b,c,aa)
                    ob=design.observe(m,yy,g,stage.cap)
                    if (not geo.sample_feasible(ob) or not np.isfinite(ob["gram"]) or
                        ob["gram"]>=old_o["gram"]):
                        break
                    trial.append(ob)
                if len(trial)==2:
                    x,atom,obs=yy,aa,trial
                    row=record(it,x,atom,obs,"strict_both_grids",
                        dict(rate=rate,alpha=alpha,mu=mu,prior_union=old,**info))
                    accepted=True;mu=max(1e-8,mu*.65);break
                for m,b,c in zip(models,base,cols):put(m,b,c,atom)
            if accepted:break
            mu=min(1e6,mu*3)
        if not accepted:break
    proj.emit("fixed_propagation_selected",target=tid,accepted=row["step"],selected=row)
    return x,atom,row
