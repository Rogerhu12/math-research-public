"""Bracket and correct extrema along one fixed-thickness, fixed-azimuth section.

solve --receipt ...from_A.json --cache CACHE --states STATES --native
      --scope full --subdivisions 1,2 --out level.json
compare --coarse level0.json --fine level1.json --out comparison.json

The source sweep direction is preserved. A local section can be metastable.
Candidate-only search checks only source sign-change intervals; a full search
also probes the other intervals. Finite samples never certify global absence.
"""
import argparse
import json
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy.optimize import brentq
from amplitude_critical_c813950b import (BranchFailure,Corrector,DEFAULT,catalog,
                                         digest,dump,sign)


def brackets(points,forces,tol):
    # A near-zero sampled point is bracketed between resolved opposite signs,
    # including when refinement lands exactly on a root.
    resolved=[(x,sign(forces[x],tol)) for x in points if sign(forces[x],tol)]
    roots=[]
    for (a,sa),(b,sb) in zip(resolved,resolved[1:]):
        if sa!=sb:
            roots.append((a,b,"minimum" if sa<0 else "maximum"))
    return roots


def barriers(extrema):
    """Two different energy barriers for traversal in decreasing C."""
    ordered=sorted(extrema,key=lambda v:v["C_mm"],reverse=True)
    full=ordered[0]
    peak=max(ordered,key=lambda v:v["U_J"])
    low=full
    rise=0.
    pair=[full,full]
    for v in ordered:
        if v["U_J"]-low["U_J"]>rise:
            rise=v["U_J"]-low["U_J"]
            pair=[low,v]
        if v["U_J"]<low["U_J"]:
            low=v
    out=dict(highest_U_J=peak["U_J"],highest_C_mm=peak["C_mm"],
                barrier_over_start_J=max(0.,peak["U_J"]-full["U_J"]),
                largest_uphill_J=rise,uphill_from_C_mm=pair[0]["C_mm"],uphill_to_C_mm=pair[1]["C_mm"])
    if all("kind" in v and "Um_J" in v and "Ub_J" in v for v in ordered):
        # Only adjacent interior extrema bound a local radial escape barrier.
        # An imposed C=0 endpoint may lie uphill without being its saddle.
        adjacent=[]
        for minimum,saddle in zip(ordered,ordered[1:]):
            if minimum["kind"]!="minimum" or saddle["kind"]!="maximum":
                continue
            d={k:saddle[k]-minimum[k] for k in ("U_J","Um_J","Ub_J")}
            adjacent.append(dict(minimum_C_mm=minimum["C_mm"],saddle_C_mm=saddle["C_mm"],
                minimum_state_sha256=minimum["state"]["sha256"],saddle_state_sha256=saddle["state"]["sha256"],
                delta_U_J=d["U_J"],delta_Um_J=d["Um_J"],delta_Ub_J=d["Ub_J"],
                split_closure_error_J=abs(d["U_J"]-d["Um_J"]-d["Ub_J"]),
                subtraction_scale_J=16*np.finfo(float).eps*(abs(saddle["U_J"])+abs(minimum["U_J"])),
                scope="adjacent stationary points on this explored smooth section in decreasing C"))
        out["adjacent_radial_escape_pairs"]=adjacent
    return out


def rel(a,b,zero):
    if max(abs(a),abs(b))<=zero:
        return 0.
    return abs(a-b)/max(abs(b),zero)


def stage_diff(a,b,gate):
    if len(a["roots"])!=len(b["roots"]) or [r["kind"] for r in a["roots"]]!=[r["kind"] for r in b["roots"]]:
        return dict(pass_gate=False,reason="extremum count or ordering differs")
    errors={}
    for j,(u,v) in enumerate(zip(a["roots"],b["roots"])):
        for k,z in (("C_mm",1e-8),("U_J",1e-10),("k_N_per_mm",1e-4)):
            errors[f"root_{j}_{k}"]=rel(u[k],v[k],z)
    for k in ("highest_U_J","barrier_over_start_J","largest_uphill_J"):
        errors[k]=rel(a["barriers"][k],b["barriers"][k],1e-10)
    # Tied endpoint energies need no unique winning-location comparison.
    if max(a["barriers"]["largest_uphill_J"],b["barriers"]["largest_uphill_J"])>1e-10:
        for k in ("uphill_from_C_mm","uphill_to_C_mm"):
            errors[k]=rel(a["barriers"][k],b["barriers"][k],1e-8)
    out=dict(pass_gate=max(errors.values(),default=0.)<=gate,relative_changes=errors,relative_gate=gate)
    pairs_a=a["barriers"].get("adjacent_radial_escape_pairs")
    pairs_b=b["barriers"].get("adjacent_radial_escape_pairs")
    if pairs_a is not None and pairs_b is not None:
        checks=[]
        for u,v in zip(pairs_a,pairs_b):
            limit=max(u["subtraction_scale_J"],v["subtraction_scale_J"])
            change={k:(abs(u[k]-v[k])/abs(v[k]) if abs(v[k])>limit else None)
                    for k in ("delta_U_J","delta_Um_J","delta_Ub_J")}
            checks.append(dict(relative_changes=change,
                min_max_split_pass=bool(all(z is not None and z<=gate for z in change.values())
                    and v["delta_U_J"]>limit and max(u["split_closure_error_J"],v["split_closure_error_J"])<=limit)))
        out["adjacent_pair_split_comparison"]=dict(counts=[len(pairs_a),len(pairs_b)],pairs=checks,
                pass_gate=bool(checks) and len(pairs_a)==len(pairs_b) and all(x["min_max_split_pass"] for x in checks))
    return out


def solve(args,cfg):
    raw=catalog([args.receipt],cfg)["profiles"]
    if len(raw)!=1:
        raise ValueError("supply one original per-direction fixed amplitude receipt")
    src=raw[0]; h=src["h_mm"]
    samples=src["samples"]
    if len(samples)<2 or abs(samples[0]["fraction"])>1e-8 or abs(samples[-1]["fraction"]-1)>1e-8:
        raise ValueError("a complete C0-to-zero source sweep is required")
    c0=samples[-1]["C_mm"]
    # Impose the real C=0 exactly despite roundoff in the source observable.
    pts=[0. if abs(r["fraction"])<=1e-12 else c0*r["fraction"] for r in samples]
    tol=cfg["force_tolerance_N"]
    F={c:r["section_force_N"] for c,r in zip(pts,samples)}
    source_br=brackets(pts,F,tol)
    selected=([i for i in range(len(pts)-1)] if args.scope=="full" else
        [i for i in range(len(pts)-1) if any(a<pts[i+1] and b>pts[i] for a,b,_ in source_br)])
    base=dict(receipt=str(args.receipt),receipt_sha256=src["receipt_sha256"],source=src["source_commit"],
              run_id=src["run_id"],mesh=src["mesh"],level=src["level"],level_order=src["level_order"],
              h_mm=h,size=src["size"],direction=src["direction"],alpha_deg=src["alpha_deg"],
              scope=args.scope,native=args.native,frame=src.get("frame","area_eckart"),subdivisions=args.subdivisions,
              native_quadrature=src.get("native_quadrature"),source_force_brackets_mm=source_br,examined_intervals=[(pts[i],pts[i+1]) for i in selected])
    if not selected:
        sample_extrema=[dict(C_mm=c,U_J=r["U_J"]) for c,r in zip(pts,samples)]
        return dict(base,status="no_interior_sign_change_on_supplied_samples",mesh_accepted=False,
                    sampled_barriers=barriers(sample_extrema),source_force_C_mm_N=[[c,F[c]] for c in pts],
                    notes="tangent roots and pairs within a sample interval remain possible")
    if not all(r["stable_stationary"] for r in samples):
        return dict(base,status="source_has_unresolved_conditional_states",mesh_accepted=False)
    inner=SimpleNamespace(cache=args.cache,states=args.states,alpha=src["alpha_deg"],size=src["size"],
        mesh=tuple(src["mesh"]),C_bracket=(0.,c0),h_bracket=(h,h),parameters=args.parameters,
        direction=src["direction"],out=args.out,native=args.native,frame=src.get("frame","area_eckart"))
    from run_amplitude import save
    model=Corrector(inner,cfg,None,src)
    base["provenance"]=model.prov
    cache={}
    def at(c):
        key=float(c)
        if key not in cache:
            cache[key]=model.section(key,h)
        return cache[key]
    def event(c,label):
        x,r=at(c)
        return dict(C_mm=float(c),U_J=r["U_J"],force_N=r["force_N"],kind=label,
                    k_N_per_mm=r["k_N_per_mm"],section_inertia=r["section_inertia"],
                    projected_residual=r["projected_residual"],
                    **{k:r[k] for k in ("Um_J","Ub_J") if k in r})
    stages=[]
    try:
        ends=[event(0.,"zero_amplitude"),event(c0,"full_amplitude")]
        force_scans=[]
        for div in args.subdivisions:
            active=set()
            for i in selected:
                active.update(map(float,np.linspace(pts[i],pts[i+1],div+1)))
            grid=sorted(active)
            force={c:at(c)[1]["force_N"] for c in grid}
            # Candidate intervals can be disjoint. Never bracket a root across
            # an unscanned gap between two disconnected selected components.
            segments=[]
            for i in selected:
                if not segments or i!=segments[-1][-1]+1:
                    segments.append([])
                segments[-1].append(i)
            rr=[]
            for seg in segments:
                region=[p for p in grid if pts[seg[0]]<=p<=pts[seg[-1]+1]]
                for a,b,kind in brackets(region,force,tol):
                    c=brentq(lambda t:at(t)[1]["force_N"],a,b,xtol=1e-7)
                    root=event(c,kind)
                    root["bracket_C_mm"]=[a,b]
                    if (kind=="minimum")!=(root["k_N_per_mm"]>0) or abs(root["k_N_per_mm"])<=cfg["curvature_tolerance_N_per_mm"]:
                        raise BranchFailure("uncertain or contradictory radial curvature at root")
                    d=min(.002*c0,.15*(b-a),.25*c,.25*(c0-c))
                    fds=[(at(c+d*v)[1]["force_N"]-at(c-d*v)[1]["force_N"])/(2*d*v) for v in (1.,.5)]
                    root["two_force_secants_N_per_mm"]=[float(v) for v in fds]
                    k=root["k_N_per_mm"]
                    lim=max(cfg["curvature_tolerance_N_per_mm"],cfg["level_relative_gate"]*abs(k))
                    root["curvature_check"]=max(abs(fds[0]-fds[1]),abs(fds[1]-k))<=lim
                    root["state"]=save(args.states,args.out.stem+f"_d{div}_r{len(rr)}",at(c)[0])
                    rr.append(root)
            force_scans.append([[c,force[c]] for c in grid])
            stages.append(dict(subdivisions=div,roots=rr,barriers=barriers(ends+rr)))
        checks=[stage_diff(a,b,cfg["level_relative_gate"]) for a,b in zip(stages,stages[1:])]
        verified=bool(checks) and all(v["pass_gate"] for v in checks) and all(r["curvature_check"] for s in stages for r in s["roots"])
        return dict(base,status="mesh_level_native_extrema" if args.native and verified else "exploratory_extrema",
                    native_and_step_pass=bool(args.native and verified),endpoints=ends,
                    force_scans_C_mm_N=force_scans,stages=stages,amplitude_step_comparisons=checks,
                    notes="root and barrier estimates on explored smooth sections; candidate-only scans exclude unsampled extremum pairs elsewhere")
    except (BranchFailure,ArithmeticError,RuntimeError,np.linalg.LinAlgError) as exc:
        return dict(base,status="fixed_thickness_extremum_unresolved",reason=str(exc),
                    completed_stages=stages,last_evaluations=model.records[-8:])



def boundary(args,cfg):
    """One q=(0,0) section supplies the boundary test on every azimuth ray."""
    from run_amplitude import save
    src=catalog([args.receipt],cfg)["profiles"]
    if len(src)!=1:
        raise ValueError("supply one fixed-amplitude source receipt")
    src=src[0]
    if not any(abs(r["fraction"])<1e-10 and r["stable_stationary"] for r in src["samples"]):
        return dict(status="no_stable_conditioned_zero_seed",receipt=str(args.receipt))
    h,frame=src["h_mm"],src.get("frame","area_eckart")
    args0=SimpleNamespace(cache=args.cache,states=args.states,alpha=src["alpha_deg"],size=src["size"],
        mesh=tuple(src["mesh"]),C_bracket=(0.,1e-6),h_bracket=(h,h),parameters=args.parameters,
        direction=src["direction"],out=args.out,native=args.native,frame=frame)
    model=Corrector(args0,cfg,None,src)
    base=dict(kind="common_zero_boundary",receipt=str(args.receipt),receipt_sha256=src["receipt_sha256"],
        size=src["size"],h_mm=h,mesh=src["mesh"],level=src["level"],level_order=src["level_order"],
        frame=frame,native_quadrature=src.get("native_quadrature"),native=args.native,provenance=model.prov,
        direction=src["direction"],scope="shared_zero_boundary")
    try:
        x,r=model.section(0.,h)
    except (BranchFailure,ArithmeticError,RuntimeError,np.linalg.LinAlgError) as exc:
        return dict(base,status="common_zero_section_unresolved",reason=str(exc),last_evaluations=model.records[-3:])
    g=np.array(r["q_reaction_N"]);K=np.array(r["q_hessian_N_per_mm"])
    rows=[]
    for a in args.angles:
        e=np.array([np.cos(np.deg2rad(2*a)),np.sin(np.deg2rad(2*a))])
        f,k=float(g@e),float(e@K@e)
        if f>cfg["force_tolerance_N"]:
            label="strict_boundary_local_minimum"
        elif f < -cfg["force_tolerance_N"]:
            label="increasing_amplitude_is_descent"
        elif abs(k)<=cfg["curvature_tolerance_N_per_mm"]:
            label="weak_boundary_higher_order_unresolved"
        elif k>0:
            label="weak_to_tolerance_positive_radial_curvature"
        else:
            label="weak_to_tolerance_negative_radial_curvature"
        rows.append(dict(alpha_deg=float(a),radial_force_N=f,radial_curvature_N_per_mm=k,
                         torque_Nmm=0.,classification=label))
    return dict(base,status="mesh_level_native_boundary" if args.native else "exploratory_boundary",
                U_J=r["U_J"],projected_residual=r["projected_residual"],section_inertia=r["section_inertia"],
                q_reaction_N=g.tolist(),q_hessian_N_per_mm=K.tolist(),rays=rows,
                state=save(args.states,args.out.stem+"_zero",x),
                qualification="one zero-harmonic shape; a different section minimum may coexist")


def boundary_compare(a,b,cfg):
    if a.get("status")!="mesh_level_native_boundary" or b.get("status")!="mesh_level_native_boundary":
        return dict(pass_gate=False,reason="both zero-amplitude states require native stationarity and positive conditional tangents")
    for key in ("size","h_mm","frame","native_quadrature","direction"):
        if a.get(key)!=b.get(key):
            return dict(pass_gate=False,reason="incompatible boundary controls, seed direction or integration rules")
    ac,bc=a["mesh"],b["mesh"]
    if (a["level_order"] is None or b["level_order"]!=a["level_order"]+1 or ac==bc or
            any(bc[i]<ac[i] for i in (0,1,2,4)) or (ac[3]>0 and not 0<bc[3]<=ac[3]) or
            (len(ac)>5 and len(bc)>5 and ac[5]!=bc[5] and (not ac[5] or bc[5]<ac[5]))):
        return dict(pass_gate=False,reason="ordered adjacent mesh and enrichment levels required")
    if [(v["alpha_deg"],v["classification"]) for v in a["rays"]]!=[(v["alpha_deg"],v["classification"]) for v in b["rays"]]:
        return dict(pass_gate=False,reason="ray identity or complementarity classification changed")
    errors={"U_J":rel(a["U_J"],b["U_J"],1e-10)}
    for p,q in zip(a["rays"],b["rays"]):
        for key,z in (("radial_force_N",cfg["force_tolerance_N"]),("radial_curvature_N_per_mm",cfg["curvature_tolerance_N_per_mm"])):
            errors[str(p["alpha_deg"])+"_"+key]=rel(p[key],q[key],z)
    return dict(pass_gate=max(errors.values())<=cfg["level_relative_gate"],relative_changes=errors,
                relative_gate=cfg["level_relative_gate"],scope="shared zero-amplitude boundary only")

def compare(a,b,cfg):
    if a.get("kind")=="common_zero_boundary" or b.get("kind")=="common_zero_boundary":
        return boundary_compare(a,b,cfg)
    if not a.get("native_and_step_pass") or not b.get("native_and_step_pass"):
        return dict(pass_gate=False,reason="both curves need original-span stationary states, curvature, and amplitude-step checks")
    if a.get("frame","area_eckart")!=b.get("frame","area_eckart"):
        return dict(pass_gate=False,reason="different body frames and azimuth observables")
    if a.get("native_quadrature")!=b.get("native_quadrature"):
        return dict(pass_gate=False,reason="different original-span integration rules")
    if any(a[k]!=b[k] for k in ("size","h_mm","alpha_deg","direction","scope")):
        return dict(pass_gate=False,reason="different physical branch or search scope")
    ac,bc=a["mesh"],b["mesh"]
    if len(ac)>5 and len(bc)>5 and ac[5]!=bc[5] and (not ac[5] or bc[5]<ac[5]):
        return dict(pass_gate=False,reason="incompatible enrichment family refinement")
    if (a.get("level_order") is None or b["level_order"]!=a["level_order"]+1 or ac==bc
        or any(bc[i]<ac[i] for i in (0,1,2,4)) or (ac[3]>0 and not 0<bc[3]<=ac[3])):
        return dict(pass_gate=False,reason="ordered adjacent mesh levels required")
    out=stage_diff(a["stages"][-1],b["stages"][-1],cfg["level_relative_gate"])
    out["scope"]=a["scope"]
    return out


def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="command",required=True)
    for mode in ("solve","boundary","compare"):
        q=sub.add_parser(mode)
        q.add_argument("--parameters",type=Path,default=DEFAULT)
        q.add_argument("--out",type=Path,required=True)
        if mode in ("solve","boundary"):
            for name in ("receipt","cache","states"):
                q.add_argument("--"+name,type=Path,required=True)
            q.add_argument("--native",action="store_true")
            if mode=="solve":
                q.add_argument("--scope",choices=("candidates","full"),default="candidates")
                q.add_argument("--subdivisions",default="1,2")
            else:
                q.add_argument("--angles",type=float,nargs="+",default=[0.,30.,45.,60.,90.])
        else:
            q.add_argument("--coarse",type=Path,required=True)
            q.add_argument("--fine",type=Path,required=True)
    a=p.parse_args()
    cfg=json.loads(a.parameters.read_text())
    if a.command=="solve":
        a.subdivisions=[int(v) for v in a.subdivisions.split(",")]
        if len(a.subdivisions)<2 or any(v<1 for v in a.subdivisions) or any(b!=2*x for x,b in zip(a.subdivisions,a.subdivisions[1:])):
            raise ValueError("supply a positive sequence of at least two successive bisection depths")
        r=solve(a,cfg)
    elif a.command=="boundary":
        r=boundary(a,cfg)
    else:
        r=compare(json.loads(a.coarse.read_text()),json.loads(a.fine.read_text()),cfg)
    dump(a.out,r)


if __name__=="__main__":
    main()
