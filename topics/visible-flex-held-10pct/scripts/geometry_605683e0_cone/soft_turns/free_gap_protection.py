"""Use the true core support gap as a continuation coordinate on a fixed meridian and disk."""
import argparse
from functools import partial
import json
from pathlib import Path
import subprocess
import sys

import numpy as np
from scipy.sparse.linalg import splu

import broad_protected as broad
import broad_transport as warm
from frozen_physical_gap import more_modes, run as refine
from frozen_protection import native, install_predictor
from physical_newton_warm import install as polish
from plateau_profile import PlateauTurns
from solve import digest, write
from steep_joint import step


def read(path):
    return json.loads((path/"summary.json").read_text())


def tangent(a):
    r,x,y,p,sc,_,_=warm.read(a.restart)
    l,g=r["protection_homotopy"],r["frozen_core_gap"]
    a.out.mkdir(parents=True,exist_ok=False)
    F,jac=native(a.source,a.restart,l);J=jac();lu=splu(J)
    dh=[2e-5,8e-6];directions={};drifts={}
    for name in ("lambda","gap"):
        solved=[]
        for h in dh:
            data=[]
            for sgn in (-1,1):
                lv=l+(sgn*h if name=="lambda" else 0.)
                gv=g+(sgn*h if name=="gap" else 0.)
                dest=a.out/f"F-{name}-{h}-{sgn}.npy"
                subprocess.run([sys.executable,"-u",__file__,"--source",a.source,"--restart",a.restart,
                                "--out",dest,"--sample",repr(lv),repr(gv)],check=True)
                data.append(np.load(dest,allow_pickle=False))
            b=(data[1]-data[0])/(2*h);d=lu.solve(-b)
            if not np.isfinite(d).all() or abs(J@d+b).max()>2e-6*max(1.,abs(b).max()):
                raise ArithmeticError("The actual sparse physical tangent is unresolved")
            solved.append(d)
        drifts[name]=float(abs(solved[1]-solved[0]).max()/max(1.,abs(solved[1]).max()))
        if drifts[name]>.004:raise ArithmeticError("Independent full variations disagree")
        directions[name]=solved[1]
    def scale(d):
        dy=d[:y.size].reshape(y.shape,order="F")
        dp=d[y.size:]/(1.+abs(p))
        # Equal weight for each normalized physical field component and each core parameter.
        return np.r_[(dy/(1.+abs(y))/np.sqrt(x.size)).ravel(),dp]
    A=scale(directions["lambda"]);B=scale(directions["gap"])
    optimum=float(-A@B/(B@B))
    # An actual local derivative must not be restricted by extrapolating it to the final protection.
    scheduled=(.24-g)/(1.-l)
    rate=optimum
    pred=directions["lambda"]+rate*directions["gap"]
    np.savez_compressed(a.out/"fixed-direction.npz",x=x,source=r["raw_sha256"],du=pred,
                        lam=l,scale=sc,lambda_tangent=directions["lambda"],gap_tangent=directions["gap"])
    metrics={str(k):float(np.linalg.norm(A+k*B)/np.linalg.norm(A)) for k in (0.,scheduled,optimum,rate)}
    out=dict(seed=r["raw_sha256"],source=digest(__file__),lambda_core=l,gap=g,peak=r["peak"],
             Fmax=float(np.max(abs(F))),dimension=J.shape[0],drifts=drifts,
             unrestricted_rate=optimum,endpoint_024_rate=scheduled,selected_rate=rate,
             relative_weighted_tangent=metrics,raw_q_derivative=r["actual_primary"]*pred[y.size])
    write(a.out/"fixed-direction.json",out)
    (a.out/"direction-ready").write_text(r["raw_sha256"]+"\n")
    print(json.dumps({"actual_lambda_gap_tangents":out}),flush=True)


def stage(a):
    r=read(a.restart);design=read(a.freeze);dr=json.loads((a.direction/"fixed-direction.json").read_text())
    if dr["seed"]!=r["raw_sha256"] or r["cap_metric_sha256"]!=broad.DISK.sha256 or not r["fixed"] or not r["solver_success"]:
        raise ValueError("The complete solved fixed meridian or its tangent changed")
    if not r["protection_homotopy"]<a.lam<=1.:raise ValueError("Invalid protection parameter")
    g=r["frozen_core_gap"]+dr["selected_rate"]*(a.lam-r["protection_homotopy"])
    if not np.isfinite(g) or r["peak"]!=design["peak"]:raise ValueError("Invalid physical support or meridian")
    if r.get("complement_core_anchor")!=design.get("complement_core_anchor"):
        raise ValueError("Incompatible angular material anchor")
    broad.GROWTH=r["support_gap_lambda_derivative"];broad.TRANSITION=r["broad_outer_transition"]+dr.get("selected_transition_rate",0.)*(a.lam-r["protection_homotopy"])
    broad.HALFWIDTH=r["material_halfwidth"]+dr.get("selected_width_rate",0.)*(a.lam-r["protection_homotopy"])
    broad.K=r["target_curvature"]+dr.get("selected_curvature_rate",0.)*(a.lam-r["protection_homotopy"])
    if "complement_core_anchor" in r:
        from broad_complement_basis import install
        install(r["complement_core_anchor"])
    angle=r["intermediate_cone_angle"]+dr.get("selected_angle_rate",0.)*(a.lam-r["protection_homotopy"])
    a.new_physical_profile=(angle!=r["intermediate_cone_angle"])
    class Actual(PlateauTurns):
        intermediate_angle=angle
    def connect(l,mu,controls):
        attach=broad.install(l,mu,controls,fixed_gap=g)
        def install(obj):
            j=np.arange(2,obj.M+1);obj.pscale=obj.q/(4*j*j-1.)
            obj._core_key=None;attach(obj)
        return install
    def goal(q,l):return g
    a.target_lambda=a.lam;a.q=r["requested_q"];a.variant="r052";a.modes=r["modes"];a.previous=None
    install_predictor(a);polish(a)
    step(a,disk=broad.DISK,port_provider=partial(more_modes,a.modes),profile=Actual,
         control=tuple(r["turn_caps"]),profile_source=broad.PROFILE,core_builder=connect,gap_target=goal,
         keep_reference=True)
    out=read(a.out)
    if (out["frozen_core_gap"]!=g or out["peak"]!=design["peak"] or out["intermediate_cone_angle"]!=angle
        or out["broad_outer_transition"]!=broad.TRANSITION or out["material_halfwidth"]!=broad.HALFWIDTH or out["target_curvature"]!=broad.K or not out["fixed"]
        or out["protection_homotopy"]!=a.lam or abs(out["axis_support_gap"]-g)>2e-11
        or out["support_gap_q_derivative"]!=0.):raise ValueError("Physical field readback disagrees")
    out.update(gap_continuation_source=digest(__file__),previous_complete_field=r["raw_sha256"],
               support_path_derivative=dr["selected_rate"],meridian_angle_path_derivative=dr.get("selected_angle_rate",0.),
               new_physical_meridian_in_design=a.new_physical_profile,material_width_derivative=dr.get("selected_width_rate",0.),
               exact_curvature_derivative=dr.get("selected_curvature_rate",0.),outer_transition_derivative=dr.get("selected_transition_rate",0.),parameter_normalization="physical-curvature",
               full_protection_refinement=False)
    write(a.out/"summary.json",out);(a.out/"controlled-ready").write_text(out["raw_sha256"]+"\n")
    print(json.dumps({"true_controlled_gap":dict(l=a.lam,g=g,rms=out["rms"],metric=out["audit"]["metric_l1"],
              raw=out["raw_sha256"],peak=out["peak"])}),flush=True)


def branch(a):
    a.out.mkdir(parents=True,exist_ok=False);prior=a.initial;stride=.016;last=None
    for i in range(1,75):
        r=read(prior);lam=r["protection_homotopy"]
        if lam==1.:break
        direction=a.out/("direction-"+r["raw_sha256"][:14])
        if a.initial_direction is not None and r["raw_sha256"]==read(a.initial)["raw_sha256"] and not direction.exists():
            source=a.initial_direction;dr=json.loads((source/"fixed-direction.json").read_text())
            if dr["seed"]!=r["raw_sha256"]:raise ValueError("Different restored full native lambda-gap tangent")
            direction.mkdir();rate=dr["unrestricted_rate"]
            with np.load(source/"fixed-direction.npz",allow_pickle=False) as zz:
                fields={k:zz[k] for k in zz.files}
            if fields["source"].item()!=r["raw_sha256"]:raise ValueError("Different restored tangent field")
            fields["du"]=fields["lambda_tangent"]+rate*fields["gap_tangent"]
            np.savez_compressed(direction/"fixed-direction.npz",**fields);dr["selected_rate"]=rate
            dr["original_tangent_sha"]=digest(source/"fixed-direction.npz");write(direction/"fixed-direction.json",dr)
            (direction/"direction-ready").write_text(dr["seed"]+"\n")
        if not (direction/"direction-ready").is_file():
            subprocess.run([sys.executable,"-u",__file__,"--differentiate","--source",a.source,
                            "--restart",prior,"--out",direction],check=True)
        trial=min(1.,lam+stride);dest=a.out/f"step-{i:03d}"
        rc=subprocess.run([sys.executable,"-u",__file__,"--source",a.source,"--restart",prior,"--freeze",a.initial,
                           "--lam",repr(trial),"--direction",direction,"--out",dest]).returncode
        if rc==22:raise RuntimeError("Implementation failure before the scientific gate")
        if rc or not (dest/"controlled-ready").is_file():
            stride/=2.
            if stride<.0003:raise RuntimeError("The controlled-gap physical branch stopped at "+str(lam))
        else:
            prior=dest;stride=min(.085,1.6*stride);last=i
    if read(prior)["protection_homotopy"]!=1.:raise RuntimeError("Physical protection is incomplete")
    final=prior;m=read(final)["modes"]
    for j,n in enumerate((m,m+1,m+3),1):
        cmd=[sys.executable,"-u",str(Path(__file__).with_name("frozen_physical_gap.py")),
             "--source",a.source,"--freeze",final,"--restart",prior,"--out",a.out/f"step-{last+j:03d}",
             "--modes",str(n),"--tol","2e-7"]
        subprocess.run(cmd,check=True);prior=a.out/f"step-{last+j:03d}"
        (prior/"controlled-ready").write_text(read(prior)["raw_sha256"]+"\n")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("source","out"):p.add_argument("--"+k,type=Path,required=True)
    for k in ("initial","restart","freeze","direction"):p.add_argument("--"+k,type=Path)
    p.add_argument("--initial-direction",type=Path);p.add_argument("--sample",type=float,nargs=2);p.add_argument("--lam",type=float)
    p.add_argument("--tol",type=float,default=4e-6);p.add_argument("--differentiate",action="store_true")
    a=p.parse_args()
    try:
        if a.sample is not None:np.save(a.out,native(a.source,a.restart,*a.sample)[0])
        elif a.differentiate:tangent(a)
        elif a.restart:stage(a)
        else:branch(a)
    except (ImportError,AttributeError,TypeError,KeyError,IndexError):
        import traceback
        traceback.print_exc();sys.exit(22)
