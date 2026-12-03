"""No-fit recovery of the fixed whole wide-waist map and its direct all-time phase metric.

The parent saved all 188 variables in two accepted fitting stages. Its first
held map was never written because the file parameter and the physical p field
used the same keyword. Here only the held-output writer is replaced. The
original position, its jets and all evaluation layouts are used unchanged.
"""
import argparse
import hashlib
import json
from pathlib import Path
import time
import traceback
import numpy as np
from scipy.linalg import eigvalsh
import r938_fit_one_closed_wide_waist_in_a_unit_angular_tangent_chart as core

def meta(path):
    return dict(name=path.name,bytes=path.stat().st_size,sha256=core.sha(path))

def atomic_npz(destination,/,**fields):
    tmp=destination.with_suffix(".tmp.npz")
    np.savez_compressed(tmp,**fields);tmp.replace(destination)
    return meta(destination)

def small_max(a):return float(np.max(np.abs(a)))

def scalar_clock(E,F,G):
    # On the finite set, use only epsilon<1 and strict denominator margins.
    # Bisection is a floating reading of the true Loewner interval, not an
    # interval-arithmetic certificate over the angles between stored points.
    def interval(v):
        upperden=1+v-G;lowerden=G-1+v
        if min(upperden.min(),lowerden.min())<=0:return None
        lo=np.max((E+F*F/upperden)/(1+v))
        hi=np.min((E-F*F/lowerden)/(1-v))
        if np.isfinite(lo) and np.isfinite(hi) and hi>=lo and hi>0:return [float(lo),float(hi)]
        return None
    lo=float(np.max(np.abs(G-1)));hi=1-2**-39
    if lo>=hi or interval(hi) is None:return 1.,np.nan,None
    for i in range(58):
        middle=(lo+hi)/2
        if interval(middle) is None:lo=middle
        else:hi=middle
    box=interval(hi)
    return float(hi),float(np.mean(box)),interval(1.e-6)

def phase_record(file,out,index):
    with np.load(file,allow_pickle=False) as a:
        t=a["t"].copy();u=a["u"].copy();p=a["p"][0].copy()
        T=a["Xt"].copy();U=a["Xu"]/p[:,None,None]
        X=a["X"].copy();pole=a["pole"].copy()
    n=len(u);nr=len(t)
    if not n%4==0 or np.max(abs(u-2*np.pi*np.arange(n)/n))>2.e-13:
        raise ValueError("Actual uniform material angles required for the quarter-phase comparison")
    E=core.dot(T,T);F=core.dot(T,U);G=core.dot(U,U);h=F/G;q=E-F*h
    if not np.isfinite([E,F,G,q]).all() or min(float(G.min()),float(q.min()))<=0:
        raise ArithmeticError("Observed original first form is singular or nonfinite")
    ids=np.arange(n);shift=(ids[None,:]-ids[:,None])%n
    active=shift<=n//4
    per=[];per_restricted=[];per_ratio=[];per_strong=[];per_clock=[];optimal=[];witnesses=[]
    strong_lower=[];at_shift=np.zeros(n//4+1);nonsym=0.;objective_strong=0.
    sampled_common_pass=0;direct_eigen_check=0.;worst=None;worstR=None;worstclock=None
    def difference(A,B,C):return (abs(A+C)+np.hypot(A-C,2*B))/2
    def pair(i,j,k):return [float(t[i]),float(u[j]),float(u[k]),float(2*np.pi*shift[j,k]/n)]
    for k in range(nr):
        e=E[k];f=F[k];g=G[k];hh=h[k,:,None];qq=q[k,:,None]
        de=e[None,:]-e[:,None];df=f[None,:]-f[:,None];dg=g[None,:]-g[:,None]
        A=(de-2*hh*df+hh*hh*dg)/qq;B=(df-hh*dg)/np.sqrt(qq*g[:,None]);C=dg/g[:,None]
        op=difference(A,B,C);ratio=1+(A+C+np.hypot(A-C,2*B))/2
        if not np.isfinite(op).all():raise ArithmeticError("Nonfinite relative pair matrix")
        full=float(op.max());clip=np.where(active,op,-1.)
        i,j=np.unravel_index(np.argmax(clip),clip.shape)
        mm=float(clip[i,j]);per.append(full);per_restricted.append(mm)
        if worst is None or mm>worst["relative_operator"]:
            worst=dict(location=pair(k,i,j),relative_operator=mm,relative_entries=[float(A[i,j]),float(B[i,j]),float(C[i,j])],
                       initial_EFG=[float(e[i]),float(f[i]),float(g[i])],shifted_EFG=[float(e[j]),float(f[j]),float(g[j])])
        rr=np.where(active,ratio,-1.);x,y=np.unravel_index(np.argmax(rr),rr.shape);rmax=float(rr[x,y])
        per_ratio.append(rmax);strong_lower.append((rmax-1)/(rmax+1))
        if worstR is None or rmax>worstR["ratio"]:
            worstR=dict(location=pair(k,x,y),ratio=rmax,any_common_metric_lower=(rmax-1)/(rmax+1))
        for aa,bb in ((i,j),(x,y)):
            oldmat=np.array([[e[aa],f[aa]],[f[aa],g[aa]]]);other=np.array([[e[bb],f[bb]],[f[bb],g[bb]]])
            lam=eigvalsh(other-oldmat,oldmat)
            direct_eigen_check=max(direct_eigen_check,abs(float(np.max(abs(lam)))-op[aa,bb]))
        rev=(-ids)%n
        nonsym=max(nonsym,small_max(e-e[rev]),small_max(f+f[rev]),small_max(g-g[rev]),
                   small_max(e-np.roll(e,n//2)),small_max(f-np.roll(f,n//2)),small_max(g-np.roll(g,n//2)))
        for m in range(n//4+1):at_shift[m]=max(at_shift[m],float(op[ids,(ids+m)%n].max()))
        strong=float(difference(e-1,f,g-1).max());per_strong.append(strong)
        objective_strong=max(objective_strong,strong)
        eps,clock,interval=scalar_clock(e,f,g);per_clock.append(eps);optimal.append(clock)
        if interval is not None:sampled_common_pass+=1
        if worstclock is None or eps>worstclock["optimal_error"]:
            worstclock=dict(t=float(t[k]),optimal_error=eps,lambda_squared=None if not np.isfinite(clock) else clock,
                            E_minmax=[float(e.min()),float(e.max())],maximum_abs_F=small_max(f))
        witnesses.append([int(i),int(j),int(x),int(y)])
    data=atomic_npz(out/f"whole-phase-pairs-{index}.npz",t=t,u=u,E=E,F=F,G=G,
                    all_ordered=per,quarter_phase=per_restricted,maximum_positive_ratio=per_ratio,
                    any_single_metric_lower=strong_lower,original_unit_clock_error=per_strong,
                    best_common_clock_error=per_clock,best_lambda_squared=optimal,
                    witnesses=np.asarray(witnesses),phase_angles=2*np.pi*np.arange(n//4+1)/n,
                    maximum_over_latitudes_at_each_phase=at_shift)
    pp0=2*float(np.max(core.norm(X)));D=max(pp0,2*float(core.norm(pole)))
    return dict(source=meta(file),rows=nr,labels=n,ordered_evaluations=nr*n*n,
                quarter_evaluations=nr*n*(n//4+1),worst_true_quarter=worst,
                all_pairs_max=float(max(per)),quarter_phase_max=float(max(per_restricted)),
                actual_full_minus_quarter=float(max(per)-max(per_restricted)),
                largest_station_full_minus_quarter=float(np.max(np.array(per)-np.array(per_restricted))),
                positive_ratio_witness_for_any_common_metric=worstR,maximum_profile_clock_error=objective_strong,
                optimal_common_clock=worstclock,stations_with_common_clock_at_target=sampled_common_pass,
                exact_stored_symmetry_departure=nonsym,independent_generalized_eigenvalue_error=direct_eigen_check,
                quarter_endpoint_error=float(at_shift[-1]),minimum_base_E_minus_F2_over_G=float(q.min()),
                sampled_D_lower=D,continuous_phase_or_grid_certified=False,fields=data)

def main():
    par=argparse.ArgumentParser()
    for key in ("config","material","parent","out"):par.add_argument("--"+key,type=Path,required=True)
    arg=par.parse_args();cfg=json.loads(arg.config.read_bytes());out=arg.out;out.mkdir(parents=True,exist_ok=True)
    started=time.monotonic_ns();doc=dict(status="restoring",old_PDE_calls=0,new_PDE_calls=0,
        fits_repeated=0,new_fits=0,complete_old_held_maps=0,held=[],phase=[],
        physical_scope="same frozen 188 variables; original true angular/radial fields are only restored")
    def save():
        doc["contained_ns"]=time.monotonic_ns()-started;core.as_json(out/"summary.json",doc)
    save()
    try:
        par=cfg["fit_parent"];ps=arg.parent/"summary.json"
        if meta(ps)!=par["summary"]:raise ValueError("Different original fit summary")
        prior=json.loads(ps.read_bytes())
        if (prior["status"]!="partial" or "multiple values for argument 'p'" not in prior["error"]
                or len(prior["stages"])!=2 or prior["held"]!=[] or prior["frozen_controls"]!=par["frozen"]):
            raise ValueError("The saved two-fit recovery scope differs")
        for key in ("frozen","last_accepted"):
            item=par[key]
            if meta(arg.parent/item["name"])!=item:raise ValueError("Different original accepted field")
        with np.load(arg.parent/par["frozen"]["name"],allow_pickle=False) as a:
            c=a["controls"].copy();ctl=a["original_material_controls"].copy()
            times=a["retained_clock"].copy();ids=a["source_nested_sha"].tolist()
            if not np.array_equal(a["mode_count"],[core.NSEED,core.NROW,core.MODES]) or float(a["tail_length"])!=core.TAIL:
                raise ValueError("Different fixed trial chart")
        with np.load(arg.parent/par["last_accepted"]["name"],allow_pickle=False) as a:
            if not np.array_equal(c,a["controls"]):raise ValueError("Accepted and frozen controls differ")
        if len(c)!=188 or ids!=core.HASHES or core.controls_read(c)!=prior["frozen_parameters"]:
            raise ValueError("Frozen physical candidate mismatch")
        # The lower-resolution archive was solely a post-fit comparison in the
        # parent. Its recorded hash stays fixed; the position itself uses level 1.
        material=cfg["material_parent"];summary=arg.material/"summary.json"
        if core.sha(summary)!=material["summary_sha256"]:raise ValueError("Different source material archive")
        seed=core.Seed(arg.material/"wide-retained-prefix-and-new-flat-collar-1.zip",1)
        if not np.array_equal(ctl,seed.controls) or not np.array_equal(times,seed.ts):
            raise ValueError("Different retained physical material or radial times")
        doc.update(restored_control=par["frozen"],restored_stage=par["last_accepted"],old_fit_rms=[s["rms"] for s in prior["stages"]],
                   status="measuring",frozen_parameters=prior["frozen_parameters"],
                   original_parent_comparison=prior["coarse_reference"])
        core.save_npz=atomic_npz
        save()
        for index,settings in enumerate(cfg["validation"]):
            item=core.held(seed,c,*settings,out,index);doc["held"].append(item);save()
            phase=phase_record(out/item["data"]["name"],out,index);doc["phase"].append(phase);save()
            print("TRUE_FIXED_WIDE_PHASE",index,phase["quarter_phase_max"],phase["optimal_common_clock"]["optimal_error"],
                  item["D_sample_lower"],item["true_max_principal"],flush=True)
        doc["status"]="completed all three restored full-map and phase layouts";save()
    except Exception as exc:
        doc.update(status="partial",error=repr(exc),traceback=traceback.format_exc());save()
        print(doc["traceback"],flush=True);raise

if __name__=="__main__":main()
