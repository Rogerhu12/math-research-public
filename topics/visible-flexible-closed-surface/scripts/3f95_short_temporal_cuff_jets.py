"""Measure the six true cuff discrepancies of the unclamped material-phase solution."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path

for var in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[var]="1"

import numpy as np

ROOT=Path(__file__).resolve().parent
KEYS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
LABELS=("P","V","U","A","B","D")


def load(stem):
    spec=importlib.util.spec_from_file_location(stem,ROOT/(stem+".py"))
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def trace(F,side,u):
    rows=[]
    for i in range(0,len(u),48):
        angles=u[i:i+48]
        full=F.real_ends.right(angles) if side else F.real_ends.left(angles)
        rows.append(np.stack([(-1 if side and a%2 else 1)*full[a,b] for a,b in KEYS]))
    return np.concatenate(rows,axis=1)


def verify_complete(d,side,u,expected):
    F=d.F
    t=np.full(len(u),float(side))
    k=d.A.MARK
    def original(t,theta):
        z=list(base(F.br,F.real_ends,F.seed,t,theta))
        for rec in F.records:
            extra=d.A.S.full.paired(F.br,rec,t,theta,KEYS,F.L)
            z=[a+b for a,b in zip(z,extra,strict=True)]
        return z
    if F.mark_identical:
        base=k.native_pair()
        out=original(t,u)
    else:
        p=k.Physical(d.A.S,F.clock)
        base=p.base
        p.original=original
        all_jets,theta=p.canonical(t,u)
        out=[k.globe(z,theta-u) for z in all_jets]
    errors=np.max(np.linalg.norm(np.stack(out)-expected,axis=-1),axis=1)
    if not np.all(np.isfinite(errors)) or np.max(errors)>3e-9:
        raise ArithmeticError(("Clamped physical jets differ from the complete position",side,errors.tolist()))
    return errors.tolist()


def gram(v,u):
    dot=lambda x,y:np.einsum("...i,...i->...",x,y)
    return np.stack((dot(v,v),dot(v,u),dot(u,u)))


def shifted_metric_error(a,b):
    e,f,g=b
    t=f/e
    q=g-f*t
    if min(float(np.min(e)),float(np.min(q)))<=0:
        raise ArithmeticError("Degenerate shifted full material metric")
    de,df,dg=a-b
    x=de/e
    y=(df-t*de)/np.sqrt(e*q)
    z=(dg-2*t*df+t*t*de)/q
    return abs((x+z)/2)+np.hypot((x-z)/2,y)


def measure(d,side,n,offset):
    F=d.F
    u=2*np.pi*(np.arange(n)+offset)/n
    old=trace(F,side,u)
    selected=np.unique(np.r_[0,n//17,n//5,n//3,n//2,3*n//4,n-1])
    check=verify_complete(d,side,u[selected],old[:,selected])
    T=load("3f95_strong_initial_metric_time_harmonics")
    eta0=T.ETA0
    phases=-eta0*np.array([.25,.5,.75,1.])
    ft=np.fft.rfft(old,axis=1)/n
    energy=np.sum(abs(ft)**2,axis=2)
    spectra=[]
    for i in range(6):
        power=energy[i].copy()
        power[0]=0.
        if n%2==0:power[-1]*=.5
        modes=np.argsort(-power)[:6]
        denom=max(float(power.sum()),1e-300)
        spectra.append(dict(jet=LABELS[i],leading=[(int(m),float(power[m]/denom)) for m in modes]))
    results=[]
    for h in phases:
        shifted=trace(F,side,u+h)
        delta=shifted-old
        ga,gb=gram(old[1],old[2]),gram(shifted[1],shifted[2])
        g0=gram(delta[1],delta[2])
        dv,du=delta[1:3]
        v,w=old[1:3]
        inner=lambda x,y:np.einsum("...i,...i->...",x,y)
        linear=np.stack((2*inner(v,dv),inner(dv,w)+inner(v,du),2*inner(w,du)))
        quad_check=float(np.max(abs(ga+linear+g0-gb)))
        if quad_check>3e-12:
            raise ArithmeticError(("Unclamped physical particular solution failed",quad_check))
        norm=np.linalg.norm(delta,axis=2)
        rows=[]
        for i in range(6):
            # The half-angle grid offset is accounted for by its DFT phase.
            m=3
            lead=2*np.real(ft[i,m][None,:]*np.exp(1j*m*(u-u[0]))[:,None]*np.expm1(1j*m*h))
            worst=int(np.argmax(norm[i]))
            rows.append(dict(jet=LABELS[i],maximum=float(norm[i,worst]),material_v=float(u[worst]),
                             rms=float(np.sqrt(np.mean(norm[i]**2))),
                             after_projected_angular_mode_three=float(np.linalg.norm(delta[i]-lead,axis=1).max())))
        defect=shifted_metric_error(ga,gb)
        ix=int(defect.argmax())
        results.append(dict(eta=float(eta0+h),h=float(h),six_jets=rows,
                 clamped_metric_peak=float(defect[ix]),metric_v=float(u[ix]),physical_identity_error=quad_check))
    return dict(side=("right" if side else "left"),angles=n,offset=offset,
        complete_coordinate_comparison=check,spatial_harmonic_energy=spectra,phases=results)


def main(o):
    T=load("3f95_strong_initial_metric_time_harmonics")
    d=T.Actual(o.manifest,o.prefix)
    if o.angles<60 or o.angles%2:raise ValueError("Use an even full-circle angular count of at least 60")
    rows=[]
    for side in (0,1):
        for n,off in ((o.angles//2,.137),(o.angles,.381)):
            rows.append(measure(d,side,n,off))
    ans=dict(stage="actual_two_cuff_unclamped_phase_differences",inputs=d.identity,parent=d.F.parent,
             positive_chart=d.F.positive_chart,parent_clock_identity=d.F.mark_identical,
             before_phase=T.ETA0,phase_variable="h=eta-eta0; both positions evaluated at the same material u=v+eta",
             source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             jets=list(LABELS),rows=rows,
             scope="true sampled complete physical endpoint traces; no global left angular or phase bound")
    if o.out:o.out.write_text(json.dumps(ans,separators=(",",":"),allow_nan=False)+"\n")
    for r in rows:
        print(json.dumps(dict(stage="actual_two_cuff_physical_phase_row",parent=d.F.parent,
             target=d.identity["bridge_initial_metric_sha256"],side=r["side"],angles=r["angles"],
             complete_jet_error=max(r["complete_coordinate_comparison"]),
             leading_modes=[z["leading"][:2] for z in r["spatial_harmonic_energy"]],
             six_endpoint=[round(z["maximum"],16) for z in r["phases"][-1]["six_jets"]],
             endpoint_residual_after_mode_three=[z["after_projected_angular_mode_three"] for z in r["phases"][-1]["six_jets"]],
             four_measured_phase_metric_peaks=[s["clamped_metric_peak"] for s in r["phases"]],
             physical_identity_error=max(s["physical_identity_error"] for s in r["phases"])),
             separators=(",",":"),allow_nan=False),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    group=p.add_mutually_exclusive_group(required=True)
    group.add_argument("--manifest",type=Path)
    group.add_argument("--prefix",type=Path)
    p.add_argument("--angles",type=int,default=1536)
    p.add_argument("--out",type=Path)
    main(p.parse_args())
