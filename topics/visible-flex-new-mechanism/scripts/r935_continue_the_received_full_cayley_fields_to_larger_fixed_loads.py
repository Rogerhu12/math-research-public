"""Continue actual nonzero fixed-metric Cayley states into larger material loads.

The input stores every spherical coefficient of the preceding full solves.
Only newly requested loads or explicitly requested finer-degree verification
are fitted. Continuation uses neighbouring physical states and preserves the
single reference profile, affine tensor, material pins, and reflection sector.
"""
import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path
from time import monotonic_ns

import numpy as np
from scipy.interpolate import CubicSpline

from r935_cubic_rational_rotation_closure_on_the_thick_octic import ThickPade
from r935_longdouble_refined_meridian_and_rotation_fields import _fraction, _json_numbers
from r935_matched_quadratic_pole_and_physical_rotation_derivatives import PoleGreenGrid
from r935_the_full_fixed_metric_cayley_equation_on_a_reflected_thick_sphere import (
    Basis, State, diagnose, dots, mesh, pinned_seed, reference, rotate_delta,
    seed_coefficients, solve, symmetric_cloud,
)


def project_native(grid,field,state):
    b=state.b
    weights=state.weight[:,0,0]*len(b.p)
    xi=np.arctanh(b.z)
    xx=np.asarray(grid.x,dtype=float)
    four=np.fft.rfft(np.asarray(field,dtype=float),axis=1)/field.shape[1]
    c=np.zeros(b.size)
    for k,(blocks,_,_) in enumerate(b.blocks):
        v=-np.sqrt(2.)*four[:,:,k].imag if k in (0,2) else np.sqrt(2.)*four[:,:,k].real
        if k==1:
            v[:,0]/=np.sqrt(2.)
        parity=1 if k==2 else -1
        spline=CubicSpline(np.r_[-xx[::-1],xx],np.vstack([parity*v[::-1],v]))(xi)
        for m,sl,Z,_,_ in blocks:
            c[sl]=Z.T@(weights*spline[:,m])
    return c


def primary_rotations(work,P,eq):
    X,Y=np.asarray(work.reference_fields(P)[:2],dtype=float)
    nx=np.sqrt(dots(X,X))
    e1=X/nx[:,:,None]
    a=dots(Y,e1)
    transverse=Y-a[:,:,None]*e1
    ny=np.sqrt(dots(transverse,transverse))
    e2=transverse/ny[:,:,None]
    normal=np.cross(e1,e2)
    out={}
    for j in (3,13):
        U,V=np.asarray(work.first[j][:2],dtype=float)*np.sqrt(np.asarray(P,dtype=float))/eq[str(j)]
        t1=U/nx[:,:,None]
        t2=(V-a[:,:,None]*t1)/ny[:,:,None]
        z=np.cross(e1,t1)+np.cross(e2,t2)
        out[j]=(z-.5*dots(normal,z)[:,:,None]*normal)/2
    return out


def projected_work(state,c,primary,t):
    fields,K=state.defect(c)
    w=fields[0]
    den=(1+dots(w,w))**2
    vals={}
    for j,v in primary.items():
        # The body variation is 2(v-w x v)/(1+|w|^2). K here is
        # already divided by sin(theta), and normalized solid-angle
        # quadrature below restores the oriented full-sphere integral.
        density=-4*dots(v-np.cross(w,v),K)/den
        signed=float(4*np.pi*np.sum(density*state.weight[:,:,0]))
        absolute=float(4*np.pi*np.sum(abs(density)*state.weight[:,:,0]))
        vals[str(j)]=dict(signed=signed,absolute=absolute,over_pin_fifth=signed/t**5)
    return vals


def hodge_position(g,P,degree,c,nz,npang,extra):
    J=degree+extra
    z,w,p=mesh(nz,npang,.267)
    ax=Basis(z,p,degree,"axial")
    pos=Basis(z,p,J,"polar")
    X,E,H=reference(g,P,z,p)
    wv=ax.apply(c)[0]
    ww=w[:,None,None]/len(p)
    projected=pos.adjoint(None,ww*rotate_delta(wv,E),ww*rotate_delta(wv,H))
    den=pos.degrees*(1+pos.degrees)
    u=np.divide(projected,den,out=np.zeros_like(projected),where=den>0)
    return J,u


def position_hessians(pos,r):
    nz,npang,ncomp=len(pos.z),len(pos.p),3
    TT,M,PP=(np.empty((nz,npang,ncomp)) for _ in range(3))
    co=(pos.z/pos.u)[:,None]
    for k,(blocks,a,da) in enumerate(pos.blocks):
        th,mix,az=(np.empty((nz,len(blocks))) for _ in range(3))
        for i,(m,sl,v,d,bu) in enumerate(blocks):
            degrees=pos.degrees[sl]
            c=r[sl]
            d2=-co*d+(m*m/pos.u[:,None]**2-degrees*(degrees+1))*v
            th[:,i]=d2@c
            mix[:,i]=((d-co*v)/pos.u[:,None])@c
            az[:,i]=(-m*m*v/pos.u[:,None]**2+co*d)@c
        TT[:,:,k]=th@a
        M[:,:,k]=mix@da
        PP[:,:,k]=az@a
    return TT,M,PP


def minimax_material(X,Y,iters):
    n=len(X)
    wt=np.full(n,1/n)
    best_lo=0.
    best_hi=float("inf")
    history=[]
    for it in range(iters+1):
        A=X-wt@X
        B=Y-wt@Y
        l,_,r=np.linalg.svd((wt[:,None]*A).T@B,full_matrices=False)
        e2=dots(A@(l@r)-B,A@(l@r)-B)
        lo=float(np.sqrt(max(0.,wt@e2)))
        hi=float(np.sqrt(max(e2)))
        best_lo=max(best_lo,lo)
        best_hi=min(best_hi,hi)
        if it%10==0 or it==iters:
            history.append([it,best_lo,best_hi])
        if hi<1.e-15 or best_hi-best_lo<1.e-7*max(best_hi,1.e-10):
            break
        # Every nonnegative normalized weight gives an independent valid
        # lower bound for the finite minimax problem. Multiplicative
        # updates concentrate the dual weight near its worst material points.
        eta=min(4.,1.5+.1*it)
        scale=e2/(hi*hi)
        wt*=np.exp(eta*(scale-np.max(scale)))
        wt/=sum(wt)
    return dict(lower=best_lo,sampled_upper=best_hi,lower_over_D_upper_2p2=best_lo/2.2,
                full_orthogonal_registration=True,points=n,history=history)


def geometric_reading(g,P,L,c,opt):
    extra=int(opt.get("position_extra_degrees",12))
    J=L+extra
    npos=int(np.ceil(1.6*J))+9
    nang=4*J+16
    J,u=hodge_position(g,P,L,c,npos,nang,extra)
    z,ww,p=mesh(npos+4,nang+9,.431)
    bp=Basis(z,p,J,"polar")
    X,E,H=reference(g,P,z,p)
    D,A,B=bp.apply(u)
    F,U,V=X+D,E+A,H+B
    dtt,dm,dpp=position_hessians(bp,u)
    sh=g.shape_at(np.arctanh(z))
    us=bp.u[:,None]
    zs=z[:,None]
    cp,sp=np.cos(p)[None,:],np.sin(p)[None,:]
    rx,rxx,rho=(np.asarray(v,dtype=float)[:,None] for v in (sh.rhox,sh.rxx,sh.rho))
    scales=np.sqrt(np.asarray(P,dtype=float))
    rt=-rx/us
    rtt=(rxx+zs*rx)/(us*us)
    dtt[:,:,0]+=rtt*cp/scales[0]
    dtt[:,:,1]+=rtt*sp/scales[1]
    dtt[:,:,2]-=zs
    # Round-frame covariant second columns. Added/subtracted source
    # Christoffel terms are tangential once the normal is formed.
    dm[:,:,0]+=(-rt/us+zs*rho/us**2)*sp/scales[0]
    dm[:,:,1]+=(rt/us-zs*rho/us**2)*cp/scales[1]
    dpp[:,:,0]+=(-rho/us**2+zs*rt/us)*cp/scales[0]
    dpp[:,:,1]+=(-rho/us**2+zs*rt/us)*sp/scales[1]
    dpp[:,:,2]-=zs
    N=np.cross(U,V)
    N/=np.sqrt(dots(N,N))[:,:,None]
    e,f,gg=dots(U,U),dots(U,V),dots(V,V)
    l,m,n=dots(N,dtt),dots(N,dm),dots(N,dpp)
    det=e*gg-f*f
    tr=(gg*l-2*f*m+e*n)/det
    K=(l*n-m*m)/det
    disc=np.maximum(0.,tr*tr-4*K)
    large=(abs(tr)+np.sqrt(disc))/2
    ix=np.unravel_index(np.argmax(large),large.shape)
    iz=np.unique(np.linspace(0,len(z)-1,min(35,len(z)),dtype=int))
    ip=np.unique(np.linspace(0,len(p)-1,min(75,len(p)),dtype=int))
    SA=symmetric_cloud(X[iz[:,None],ip])
    SB=symmetric_cloud(F[iz[:,None],ip])
    return dict(sample_max_abs_principal_curvature=float(large[ix]),
                sample_curvature_radius=float(1/large[ix]),peak_material=[float(z[ix[0]]),float(p[ix[1]])],
                sample_min_gaussian=float(np.min(K)),sample_min_reference_area=float(np.min(np.sqrt(det))),
                minimax_material=minimax_material(SA,SB,int(opt.get("dual_iterations",55))))


def restore(previous):
    levels=[v for v in previous["levels"] if v.get("loads")]
    high=max(v["degree"] for v in levels)
    keys=Basis([.37],[.19],high,"axial").keys
    source=next(v for v in reversed(levels) if v["degree"]==high)
    good={}
    for v in source["loads"]:
        c=v["coefficients"]
        if len(c)!=len(keys):
            raise ValueError("received physical coefficient ordering and degree disagree")
        good[float(v["load"])]=dict(zip(keys,c,strict=True))
    return high,good


def main(old,cfg,previous,out,group):
    start=monotonic_ns()
    excluded=0
    opt=dict(cfg["search"].get("sphere_larger_load",{}))
    opt.setdefault("newton",7)
    opt.setdefault("linear_iterations",260)
    if int(previous["group"])!=group:
        raise ValueError("received source comes from another principal ray")
    mid=lambda seq:sum(map(Fraction,seq))/2
    ratio=mid(old["mixed_roots"][group]["mixed_ratio"])
    q2=mid(old["mixed_roots"][group]["q_squared"])
    physical=dict(a=str(old["profile_a"]),bd=[str(mid(v)) for v in old["static_proof"]["rectangle"]],
                  sigma=str(old["sigma"]),q_squared=str(q2),canonical_seed_ratio=str(ratio))
    if physical!=previous["metric"]:
        raise ValueError("received continuation changed the fixed material")
    original,archive=restore(previous)
    report=dict(identity=cfg["identity"],static=cfg["static"],group=group,metric=physical,
                previous_identity=previous["identity"],previous_highest_degree=original,
                received_loads=sorted(archive),levels=[])
    def emit(label,x):
        nonlocal excluded
        t=monotonic_ns()
        print("R935_LARGER_CAYLEY",group,label,json.dumps(_json_numbers(x),separators=(",",":"),allow_nan=False),flush=True)
        excluded+=monotonic_ns()-t
    def save():
        nonlocal excluded
        t=monotonic_ns()
        report["exclusive_science_ns"]=t-start-excluded
        out.mkdir(parents=True,exist_ok=True)
        raw=(json.dumps(_json_numbers(report),separators=(",",":"),allow_nan=False)+"\n").encode()
        (out/"summary.tmp").write_bytes(raw)
        (out/"summary.tmp").replace(out/"summary.json")
        excluded+=monotonic_ns()-t
        return raw
    try:
        n,xi,ph=opt.get("pole_grid",[576,9,384])
        g=PoleGreenGrid(old,cfg,n,xi)
        ids=[g.closest(j) for j in (3,13)]
        work=ThickPade(g,ph,[3,13],ids,Fraction(old["sigma"]))
        rot,P,base=work.four(_fraction(ratio),np.sqrt(_fraction(q2)))
        primary=primary_rotations(work,P,base["equatorial_eigenfunctions"])
        report["pole_seed"]=dict(grid=[n,xi,ph],indices=ids,radial_fifth=base["radial_fifth"])
        loads=list(map(float,opt.get("loads",[.036,.06,.1,.16,.24])))
        requested_extra=list(map(float,opt.get("refined_loads",[])))
        prior={}
        degrees=opt.get("degrees",[48,62])
        for layer,degree in enumerate(degrees):
            L=int(degree)
            z,wt,p=mesh(int(np.ceil(1.5*L))+5,4*L+10,.031)
            state=State(g,P,z,wt,p,L)
            zz,ww,pp=mesh(len(z)+7,len(p)+13,.399)
            held=State(g,P,zz,ww,pp,L)
            seed=seed_coefficients(g,rot,state)
            pin=state.b.pin()
            directions={j:held.b.apply(project_native(g,v,held))[0] for j,v in primary.items()}
            keys=state.b.keys
            lift=lambda c:np.array([c.get(k,0.) for k in keys])
            actual={t:lift(c) for t,c in archive.items()}
            new={}
            cases=sorted(set(loads+(requested_extra if layer==len(degrees)-1 else [])),key=abs)
            level=dict(degree=L,train=[len(z),len(p)],holdout=[len(zz),len(pp)],loads=[])
            report["levels"].append(level)
            for t in cases:
                seed_t,meta=pinned_seed(seed,pin,t)
                options=[("physical_polar_seed",seed_t)]
                row=dict(load=t,seed=meta)
                if t in archive:
                    orig=lift(archive[t])
                    row["frozen_received"]=held.scores(orig)
                    options.append(("received_same_load",orig))
                if t in prior:
                    coarse=lift(prior[t])
                    row["preceding_frozen"]=held.scores(coarse)
                    options.append(("previous_degree",coarse))
                    enriched=np.array([prior[t].get(k,v) for k,v in zip(keys,seed_t,strict=True)])
                    options.append(("previous_degree_and_new_polar_modes",enriched))
                lower=sorted([v for v in actual if abs(v)<abs(t) and v*t>0],key=abs)
                if lower:
                    a=lower[-1]
                    options.append(("neighbor_scaled",actual[a]*t/a))
                    seed_a,_=pinned_seed(seed,pin,a)
                    options.append(("neighbor_and_nonlinear_polar_increment",actual[a]+seed_t-seed_a))
                    if len(lower)>=2:
                        b=lower[-2]
                        predictor=actual[a]+(t-a)/(a-b)*(actual[a]-actual[b])
                        options.append(("two_received_states_secant",predictor))
                name,initial=min(options,key=lambda pair:state.scores(pair[1])["rms"])
                row["initial_source"]=name
                c,solver=solve(state,initial,t,opt)
                row["solver"]=solver
                row["independent_cayley"]=held.scores(c)
                row["actual_primary_action_projection"]=projected_work(held,c,directions,t)
                if lower:
                    a=lower[-1]
                    row["interpolated_half_step"]=dict(load=(a+t)/2,independent_cayley=held.scores((c+actual[a])/2))
                row["positions"]=diagnose(g,P,L,c,opt)
                row["geometry"]=geometric_reading(g,P,L,c,opt)
                row["coefficients"]=c.tolist()
                level["loads"].append(row)
                actual[t]=c
                new[t]=dict(zip(keys,c,strict=True))
                d=row["positions"]
                emit("new_fixed_load",dict(L=L,t=t,curl=row["independent_cayley"],gram=d["max_relative_gram_components"],
                     trace=d["north_developed_equator"]["maximum"],rms=d["material_registered_rms"],
                     lower=row["geometry"]["minimax_material"]["lower"],
                     curvature_radius=row["geometry"]["sample_curvature_radius"],
                     pair_radius=d["sampled_ordered_tangent_ball_radius"],
                     projected=row["actual_primary_action_projection"]))
                save()
            prior=new
        report["status"]="received fixed metric continued and reread at the requested nonzero larger material loads"
    except (ArithmeticError,ValueError,OverflowError,np.linalg.LinAlgError) as e:
        report["status"]="larger-load reading incomplete"
        report["error"]=repr(e)
        emit("failure",dict(status=report["status"],error=report["error"],completed_loads=[len(v["loads"]) for v in report["levels"]]))
    raw=save()
    emit("receipt",dict(exclusive_science_ns=report["exclusive_science_ns"],summary_bytes=len(raw),
                       summary_sha256=hashlib.sha256(raw).hexdigest()))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k in ("static","config","previous","out"):
        p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--group",type=int,required=True)
    a=p.parse_args()
    main(*(json.loads(getattr(a,k).read_text()) for k in ("static","config","previous")),a.out,a.group)

