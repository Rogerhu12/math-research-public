"""Advance the q151 material orientation only from accepted native equilibria."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile
import time

import numpy as np

from amplitude_free_spline import FreeShell
from amplitude_native_polish import polish_many
from amplitude_native_quadrature import NativeQuadrature
from amplitude_orientation import EqualitySystem, OrientationShell
from amplitude_readback import readback_many
from amplitude_stability import lowest_mode, stable_tangent
from run_amplitude import provenance, sha, write


def number(x):
    return round(float(x),11)


def segment(start,end,step,windows):
    """Include every window edge exactly in both traversal directions."""
    if not np.isfinite([start,end,step]).all() or step<=0:
        raise ValueError("Invalid angle schedule")
    direction=1 if end>=start else -1
    edges={number(start),number(end)}
    for lo,hi,local in windows:
        if not (0<=lo<hi<=180 and 0<local<=step):
            raise ValueError("Windows require 0 <= low < high <= 180 and 0 < local step <= basic step")
        edges.update(number(v) for v in (lo,hi) if min(start,end)<v<max(start,end))
    ordered=sorted(edges,reverse=direction<0)
    result=[]
    for a,b in zip(ordered,ordered[1:]):
        midpoint=.5*(a+b)
        size=min([step]+[small for lo,hi,small in windows if lo<=midpoint<=hi])
        current=a
        while abs(b-current)>1e-10:
            following=number(current+direction*min(size,abs(b-current)))
            if following==current:
                raise ValueError("Angle step smaller than the recorded angular precision")
            result.append(following)
            current=following
    return result


def schedule(start,step,windows,direction,end=None):
    if direction=="cycle":
        if abs(start)>1e-10 or end is not None:
            raise ValueError("A full forward/reverse cycle starts at zero and ends at zero")
        return [("forward",0.)]+[("forward",x) for x in segment(0.,180.,step,windows)]+[
            ("reverse",180.)]+[("reverse",x) for x in segment(180.,0.,step,windows)]
    end=(180. if direction=="forward" else 0.) if end is None else end
    if not (0<=start<=180 and 0<=end<=180) or ((end-start)*(1 if direction=="forward" else -1)<0):
        raise ValueError("Invalid range for the requested traversal direction")
    return [(direction,number(start))]+[(direction,x) for x in segment(start,end,step,windows)]


def axes(alpha):
    theta=np.deg2rad(2*alpha)
    e=np.array([np.cos(theta),np.sin(theta)])
    return e,np.array([-e[1],e[0]])


def save_state(states,name,x):
    states.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=states,suffix=".npy",delete=False) as stream:
        tmp=Path(stream.name)
        np.save(stream,np.asarray(x),allow_pickle=False)
    path=states/(name+".npy")
    os.replace(tmp,path)
    return dict(file=path.name,sha256=sha(path),coefficients=len(x))


def load_state(states,entry,n):
    path=states/entry["file"]
    if sha(path)!=entry["sha256"]:
        raise ValueError("Checkpoint state hash mismatch: "+str(path))
    x=np.load(path,allow_pickle=False)
    if x.shape!=(n,) or entry["coefficients"]!=n or not np.isfinite(x).all():
        raise ValueError("Invalid checkpoint state vector")
    return x


class NativeCycle:
    def __init__(self,model,cache,cfg,*,compact_predictor=False,native_newton_after=2,
                 escape_mm=(.001,.01,.05,.2),energy_tie_J=1e-12,peak_search=False):
        self.m=model
        self.cache=cache
        self.tol=float(cfg.get("stationarity_tolerance",2e-5))
        self.grid=cfg["native_quadrature"]
        self.order=int(cfg.get("readback_gauss",4))
        self.nangle=int(cfg.get("readback_n_angle",256))
        self.maxsteps=int(cfg.get("native_polish_max_steps",12))
        self.after=native_newton_after
        self.compact=OrientationShell(model) if compact_predictor else None
        self.full=EqualitySystem(model,model.constraints)
        self.zero=np.r_[np.zeros(len(model.G)),-model.q0]
        self.esc=tuple(sorted(set(float(s) for s in escape_mm)))
        if not self.esc or self.esc[0]<=0 or energy_tie_J<0:
            raise ValueError("Invalid perturbation or energy tie")
        self.tie=energy_tie_J
        self.peak_search=bool(peak_search)
        self.grid_id=NativeQuadrature(model.geometry,self.order,self.nangle,self.grid).metadata()
        self.weights=model.w/model.w.sum()

    def distances(self,dx):
        displacement=(self.m.position_basis@dx).reshape(-1,3)
        squared=np.einsum("ni,ni->n",displacement,displacement)
        return float(np.sqrt(self.weights@squared)),float(np.sqrt(max(squared)))

    def projection(self,prior,alpha):
        m=self.m
        e,s=axes(alpha)
        B=np.vstack((m.G,s@m.A))
        ray=EqualitySystem(m,B)
        target=np.r_[np.zeros(len(m.G)),-s@m.q0]
        def project(system,data):
            rhs=np.r_[np.zeros(m.n),data/system.norms-system.rows@prior]
            lu,scale=system.reference
            dx=(scale*lu.solve(scale*rhs))[:m.n]
            return system.fix(prior+dx,data)
        x=project(ray,target)
        active=float(e@(m.q0+m.A@x))<=1e-10
        if active:
            x=project(self.full,self.zero)
        return x,dict(kind="orientation",alpha_deg=float(alpha),active_zero=active),ray,target

    def correct(self,x,control):
        xs,records,audits,matrices=polish_many(self.m,[x],[control],cache=self.cache,
            order=self.order,n_angle=self.nangle,quadrature_config=self.grid,tolerance=self.tol,
            max_steps=self.maxsteps,native_newton_after=self.after,final_peak_search=False,
            stability=True,return_tangents=True)
        return dict(x=xs[0],initial=x,rb=records[0],audit=audits[0],H=matrices[0])

    def feasible_stationary(self,p):
        x,rb,audit=p["x"],p["rb"],p["audit"]
        return bool(audit["native_stationarity_pass"] and rb["orientation_kkt_pass"] and
                    rb["orientation_kkt_dual_residual"]<=self.tol and
                    rb["native_quadrature_identity"]==self.grid_id["integration_sha256"] and
                    rb["min_area_ratio"]>1e-8 and np.linalg.norm(self.m.G@x,np.inf)<=1e-10 and
                    self.m.polar_frame_record(x)["frame_proper"])

    def stable(self,p):
        a=p["audit"];I=a.get("critical_tangent_inertia",{})
        return bool(self.feasible_stationary(p) and p["H"] is not None and
                    a.get("stable_computed_tangent") and I.get("negative")==0 and I.get("near_zero")==0 and
                    a.get("hessian_quadrature_identity")==self.grid_id["integration_sha256"])

    def critical(self,p,ray):
        rb=p["rb"]
        strict=bool(rb["active_zero"] and rb["radial_force_N"]>rb["radial_force_tolerance_N"])
        return (self.full if strict else ray),("strict_active_fixed_section" if strict else
               "weak_endpoint_half_cone_signs" if rb["active_zero"] else "interior_free_amplitude_ray")

    def escaped(self,p,ray,target):
        """Try both orientations of the actual unstable mode near this stationary field."""
        ctrl=p["audit"]["controls"]
        critical,scope=self.critical(p,ray)
        lam,v=lowest_mode(p["H"],critical.rows,self.m.reference_hessian)
        event=dict(critical_space=scope,lowest=lam,probes=[],computed_negative_count=p["audit"]["critical_tangent_inertia"]["negative"],
                   tested_directions="two signs of the lowest computed native critical mode")
        if lam>=0:
            event["reason"]="negative inertia without a resolved negative mode"
            return [],event
        field=(self.m.position_basis@v).reshape(-1,3)
        pivot=np.argmax(abs(field))
        if field.ravel()[pivot]<0:
            v=-v
        scale=self.distances(v)[1]
        if not np.isfinite(scale) or scale<=0:
            raise ArithmeticError("Zero physical size of the native negative mode")
        e,_=axes(ctrl["alpha_deg"])
        trials=[];controls=[];labels=[]
        for delta in self.esc:
            for sign in (-1,1):
                x=p["x"]+sign*delta*v/scale
                x=critical.fix(x,self.zero if critical is self.full else target)
                c=float(e@(self.m.q0+self.m.A@x))
                if c< -1e-10:
                    continue
                if c<=1e-10:
                    x=self.full.fix(x,self.zero)
                trials.append(x);controls.append(dict(ctrl,active_zero=bool(c<=1e-10)))
                labels.append((sign,delta))
        if not trials:
            return [],event
        rr=readback_many(self.m,trials,self.cache,order=self.order,n_angle=self.nangle,
                         controls=controls,quadrature_config=self.grid,tolerance=self.tol,peak_search=False)
        chosen={}
        for x,c,r,(sgn,d) in zip(trials,controls,rr,labels):
            change=r["U_J"]-p["rb"]["U_J"]
            dec=bool(r["ray_feasible"] and r["min_area_ratio"]>1e-8 and
                     self.m.polar_frame_record(x)["frame_proper"] and
                     change< -128*np.finfo(float).eps*max(abs(p["rb"]["U_J"]),1e-14))
            event["probes"].append(dict(sign=sgn,initial_mm=d,native_energy_change_J=change,
                                        feasible_native_descent=dec))
            if dec and sgn not in chosen:
                chosen[sgn]=(x,c,d)
        results=[]
        for sgn,(x,c,d) in chosen.items():
            v=self.correct(x,c)
            v["escape_sign"]=sgn;v["escape_initial_mm"]=d
            results.append(v)
        return results,event

    def step(self,prior,alpha):
        initial,ctrl,ray,target=self.projection(prior,alpha)
        stage=dict(projected_rms_mm=self.distances(initial-prior)[0],
                   predictor_kind="previous_native_reference_metric_projection",
                   negative_mode_event=None)
        predictor=getattr(self,"phase_predictor",None)
        if predictor is not None:
            initial,decision=predictor.propose(self,prior,alpha,initial,ctrl,ray,target)
            stage.update(phase_prediction=decision,predictor_kind=decision["selected"])
        if self.compact is not None:
            initial,diagnostic=self.compact.solve(alpha,initial=initial,stability=False,tolerance=self.tol)
            ctrl=dict(ctrl,active_zero=diagnostic["active_zero"])
            stage.update(predictor_kind="previous_native_then_compact_orientation",compact_iterations=diagnostic["orientation_iterations"])
        seed=self.correct(initial,ctrl)
        pool=[seed]
        if self.feasible_stationary(seed) and not self.stable(seed) and seed["H"] is not None:
            if seed["audit"].get("critical_tangent_inertia",{}).get("negative",0):
                alternatives,event=self.escaped(seed,ray,target)
                pool.extend(alternatives)
                stage["negative_mode_event"]=event
        good=[q for q in pool if self.stable(q)]
        for q in pool:
            q["distance_mm"]=self.distances(q["x"]-prior)[0]
        if not good:
            return None,pool,stage
        minimum=min(q["rb"]["U_J"] for q in good)
        tied=[q for q in good if q["rb"]["U_J"]<=minimum+self.tie]
        winner=min(tied,key=lambda q:(q["distance_mm"],q.get("escape_sign",0)))
        stage["stable_candidates"]=len(good)
        stage["multiple_distinct_stable_candidates"]=any(
            self.distances(q["x"]-v["x"])[1]>1e-7 for i,q in enumerate(good) for v in good[i+1:])
        stage["tie_tolerance_J"]=self.tie
        stage["distance_metric"]="Cartesian displacement RMS with the compact reference-A area weights"
        stage["selection"]="lowest measured native energy of reached stable candidates, then predecessor RMS in the stated energy tie"
        if self.peak_search:
            rb=readback_many(self.m,[winner["x"]],self.cache,order=self.order,n_angle=self.nangle,
                             controls=[winner["audit"]["controls"]],quadrature_config=self.grid,tolerance=self.tol,peak_search=True)[0]
            winner["rb"]=rb
            if not self.stable(winner) or rb["native_peak_grid_identity"]!=self.grid_id["peak_rule_sha256"]:
                stage["rejection"]="final full readback did not verify stationarity and common peak search"
                return None,pool,stage
        crit,scope=self.critical(winner,ray)
        H=winner["H"]
        full=stable_tangent(H,self.full.rows,self.m.reference_hessian)
        free=winner["audit"]["critical_tangent_inertia"] if crit is ray else stable_tangent(H,ray.rows,self.m.reference_hessian)
        stage.update(section_inertia=full,ray_inertia=free,critical_space=scope)
        # Inertia is the sign check; value probes are supplementary evidence
        # and report their own numerical failure rather than hide it.
        eigs={}
        for name,system in (("fixed_C",self.full),("free_C_ray",ray)):
            try:
                eigs[name]=dict(lowest=lowest_mode(H,system.rows,self.m.reference_hessian,False)[0])
            except (ArithmeticError,RuntimeError,ValueError) as err:
                eigs[name]=dict(error=str(err))
        stage["lowest_reference_normalized"]=eigs
        if full.get("negative")!=0 or full.get("near_zero")!=0:
            stage["rejection"]="native fixed-C section is not positive"
            return None,pool,stage
        return winner,pool,stage

def stamp_step(branch,record,previous):
    entry=dict(branch=branch,record=record,parent_entry_sha256=previous)
    raw=json.dumps(entry,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
    return dict(entry,entry_sha256=hashlib.sha256(raw).hexdigest())


def checkpoint_identity(model,args,case,mesh,cfg,plan,anchor):
    p=provenance(args.parameters,args.cache)
    script=Path(__file__).resolve()
    p["script_sha256"]["scripts/"+script.name]=sha(script)
    for name in ("q151_ritz.py","phase_mechanics.py"):
        path=script.parent/name
        if path.is_file():
            p["script_sha256"]["scripts/"+name]=sha(path)
    enabled=bool(getattr(args,"strict_zero_alias",False))
    if enabled:
        alias_path=script.with_name("amplitude_strict_zero_alias_c813950b.py")
        p["script_sha256"]["scripts/"+alias_path.name]=sha(alias_path)
    recipe=dict(size=case["size"],h_mm=case["h_mm"],mesh=mesh,numerical_source_commit=p["source_commit"],
        input_sha256=p["input_sha256"],parameter_sha256=p["parameter_sha256"],script_sha256=p["script_sha256"],
        basis_signature=model.basis_signature,control_signature=model.control_signature,
        targets=plan,anchor=anchor,native_quadrature=cfg["native_quadrature"],
        stationarity_tolerance=cfg.get("stationarity_tolerance",2e-5),readback_gauss=cfg.get("readback_gauss",4),
        step=args.step,min_step=args.min_step,max_jump_fraction=args.refine_jump_fraction,energy_tie_J=args.energy_tie_J,
        compact_predictor=args.compact_predictor,native_newton_after=args.native_newton_after,peak_search=args.peak_search)
    if enabled:
        recipe["strict_zero_alias"]=True
    mode=getattr(args,"phase_tangent",None)
    if mode:
        from amplitude_phase_migration_c813950b import ADDED, descriptor
        for relative in ADDED:
            p["script_sha256"][relative]=sha(script.parent/Path(relative).name)
        recipe["phase_predictor"]=descriptor(mode)
    code=hashlib.sha256(json.dumps(recipe,sort_keys=True,separators=(",",":")).encode()).hexdigest()
    return p,recipe,code


def external_anchor(path,index,state_dir,model,engine,inputs):
    doc=json.loads(path.read_text())
    if doc["branch"] not in ("forward","reverse") or doc["input_sha256"]!=inputs or not 0<=index<len(doc["records"]):
        raise ValueError("Starting row must identify an orientation equilibrium on this geometry")
    row=doc["records"][index]
    x=load_state(state_dir,row["state"],model.n)
    if (row["basis_signature"]!=model.basis_signature or row["control_signature"]!=model.control_signature or
            row["size"]!=model.size or row["h_mm"]!=model.h_mm):
        raise ValueError("Starting state has a different body frame, trial space, thickness or size")
    rb,a=row["native_readback"],row["native_polish"]
    identity=engine.grid_id["integration_sha256"]
    e,s=axes(row["alpha_deg"]);moment=model.q0+model.A@x
    inertia=a.get("critical_tangent_inertia",{})
    if (a["controls"]["kind"]!="orientation" or abs(a["controls"]["alpha_deg"]-row["alpha_deg"])>1e-10 or
            a["controls"]["active_zero"]!=rb["active_zero"] or rb["state_sha256"]!=row["state"]["sha256"] or
            a["state_sha256"]!=row["state"]["sha256"] or not a.get("stable_computed_tangent") or
            not a["native_stationarity_pass"] or a.get("hessian_quadrature_identity")!=identity or
            rb.get("native_quadrature_identity")!=identity or not rb.get("orientation_kkt_pass") or
            rb["orientation_kkt_dual_residual"]>engine.tol or rb["min_area_ratio"]<=1e-8 or
            inertia.get("negative")!=0 or inertia.get("near_zero")!=0 or not model.polar_frame_record(x)["frame_proper"] or
            np.linalg.norm(model.G@x,np.inf)>1e-10 or abs(s@moment)>1e-10 or
            abs(e@moment-rb["control_C_mm"])>1e-10 or rb["control_C_mm"]< -1e-10):
        raise ValueError("Starting equilibrium lacks the matching native KKT, cone stability, or coordinate evidence")
    if rb.get("native_peak_search_performed") and rb.get("native_peak_grid_identity")!=engine.grid_id["peak_rule_sha256"]:
        raise ValueError("Starting extrema search uses a different grid")
    if engine.peak_search and not rb.get("native_peak_search_performed"):
        checked=readback_many(model,[x],engine.cache,order=engine.order,n_angle=engine.nangle,controls=[a["controls"]],
            tolerance=engine.tol,quadrature_config=engine.grid,peak_search=True)[0]
        if (not checked["orientation_kkt_pass"] or checked["orientation_kkt_dual_residual"]>engine.tol or
                checked["native_peak_grid_identity"]!=engine.grid_id["peak_rule_sha256"] or
                checked["native_quadrature_identity"]!=identity):
            raise ValueError("Starting field failed the common-grid readback")
        row=dict(row,native_readback=dict(checked,state_sha256=row["state"]["sha256"]),
                 native_polish=dict(a,final_peak_search=True),external_anchor_peak_readback=True)
        row.update({k:v for k,v in checked.items() if k.endswith("_pct") or k.endswith("_MPa")})
    return doc,row,x


def candidate_records(pool,engine,states,name,winner):
    result=[]
    for i,q in enumerate(pool):
        r=q["rb"];audit=q["audit"]
        result.append(dict(state=save_state(states,name if q is winner else name+f"_candidate{i}",q["x"]),
            native_U_J=r["U_J"],C_mm=r["control_C_mm"],active_zero=r["active_zero"],
            native_orientation_kkt_dual=r["orientation_kkt_dual_residual"],native_critical_tangent=audit.get("critical_tangent_inertia"),
            native_stationary=engine.feasible_stationary(q),native_stable=engine.stable(q),native_quadrature_identity=r["native_quadrature_identity"],
            source_perturbation_sign=q.get("escape_sign"),source_perturbation_mm=q.get("escape_initial_mm"),predecessor_rms_mm=q["distance_mm"]))
    return result


def make_record(model,winner,stage,states,name,parent,alpha):
    x=winner["x"];r=dict(winner["rb"]);a=dict(winner["audit"])
    entry=save_state(states,name,x);seed=save_state(states,name+"_predictor",winner["initial"])
    result=model.record(x,alpha,r["control_C_mm"]/model.C0)
    for key in ("U_J","Um_J","Ub_J","torque_Nmm","dU_dC_N","projected_gradient_dual_norm"):
        result["solver_"+key]=result[key]
    for key in ("U_J","Um_J","Ub_J","torque_Nmm","min_area_ratio","projected_gradient_dual_norm","dU_dqx_N","dU_dqy_N"):
        result[key]=r[key]
    result.update({k:v for k,v in r.items() if k.endswith("_pct") or k.endswith("_MPa")})
    a["state_sha256"]=r["state_sha256"]=entry["sha256"]
    a["final_peak_search"]=bool(r.get("native_peak_search_performed",False))
    result.update(state=entry,solver_state_before_native_polish=seed,predictor_kind=stage["predictor_kind"],
        parent_native_state_sha256=parent,accepted_step=True,turnaround_alias=False,native_readback=r,native_polish=a,
        orientation_dual_residual=r["orientation_dual_residual"],orientation_kkt_dual_residual=r["orientation_kkt_dual_residual"],
        orientation_stable=True,critical_tangent_inertia=a["critical_tangent_inertia"],section_inertia=stage["section_inertia"],
        native_free_amplitude_ray_inertia=stage["ray_inertia"],native_critical_space=stage["critical_space"],
        native_lowest_reference_normalized=stage["lowest_reference_normalized"],dU_dC_N=r["radial_force_N"],
        active_zero=a["controls"]["active_zero"],orientation_termination="native KKT and critical tangent accepted before next angle",
        converged=True,mesh_converged=False,step_selection=stage)
    return result


def run(args):
    started=time.monotonic()
    cfg=json.loads(args.parameters.read_text())
    case=next(c for c in cfg["cases"] if c["id"]==args.case)
    mesh=next(m for m in cfg["levels"] if m["name"]==args.level)
    if mesh.get("frame")!="polar_caps" or "native_quadrature" not in cfg:
        raise ValueError("Native serial continuation requires the explicit common grid and polar frame")
    if args.step<=0 or not 0<args.min_step<=args.step or args.native_newton_after<1:
        raise ValueError("Invalid step or Newton settings")
    if args.refine_jump_fraction is not None and args.refine_jump_fraction<=0:
        raise ValueError("Jump subdivision threshold must be positive")
    if bool(args.start_receipt)!=bool(args.start_states):
        raise ValueError("Supply external receipt and coefficient directory together")
    model=FreeShell(args.cache,case["size"],case["h_mm"],mesh["n_meridian"],mesh["n_angular"],
        **{k:mesh[k] for k in ("quad","split_source","source_stride","radial_refine","family_order","frame","gauge_n_angle","control_n_angle") if k in mesh})
    engine=NativeCycle(model,args.cache,cfg,compact_predictor=args.compact_predictor,native_newton_after=args.native_newton_after,
                       energy_tie_J=args.energy_tie_J,peak_search=args.peak_search)
    phase_mode=getattr(args,"phase_tangent",None)
    transition=getattr(args,"phase_migration_manifest",None)
    parent_bundle=getattr(args,"phase_parent_bundle",None)
    if bool(transition)!=bool(parent_bundle) or (transition and not phase_mode) or (phase_mode and args.compact_predictor):
        raise ValueError("Phase migration requires its parent bundle and exclusive phase predictor")
    if phase_mode:
        from amplitude_phase_predictor_c813950b import PhasePredictor
        engine.phase_predictor=PhasePredictor(phase_mode)
    strict_steps=None
    if getattr(args,"strict_zero_alias",False):
        from amplitude_strict_zero_alias_c813950b import StrictZeroSteps
        strict_steps=StrictZeroSteps(engine)
    ext=None;anchor=dict(kind="natural_A")
    if args.start_receipt:
        hashes=provenance(args.parameters,args.cache)["input_sha256"]
        ext=external_anchor(args.start_receipt,args.start_index,args.start_states,model,engine,hashes)
        doc,r,x=ext
        anchor=dict(kind="external_native_equilibrium",receipt_sha256=sha(args.start_receipt),state_sha256=r["state"]["sha256"],
            index=args.start_index,source_run=doc["run_id"],source_commit=doc["source_commit"],
            preceding_path_native_serial=bool(doc.get("native_polish_before_next_angle")))
    start=ext[1]["alpha_deg"] if ext else 0.
    plan=schedule(start,args.step,args.window,args.direction,args.end_angle)
    prov,recipe,key=checkpoint_identity(model,args,case,mesh,cfg,plan,anchor)
    if getattr(args,"expect_fingerprint",None) is not None and args.expect_fingerprint!=key:
        raise ValueError("Restored trajectory fingerprint differs")
    tag=f"{args.case}_{args.level}_serial_s{args.step:g}_{key[:12]}"
    args.out.mkdir(parents=True,exist_ok=True)
    import fcntl
    lock=(args.out/(tag+".lock")).open("a")
    fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    path=args.out/(tag+"_checkpoint.json")
    base=dict(case_id=args.case,size=case["size"],h_mm=case["h_mm"],mesh=mesh,level=args.level,level_order=mesh["order"],
        parameters=cfg,angle_step_deg=args.step,minimum_refined_step_deg=args.min_step,continuation_scheme="native_predecessor",
        anchor=anchor,requested_direction=args.direction,requested_start_deg=start,requested_end_deg=plan[-1][1],
        requested_windows_deg=args.window,full_peak_search_requested=args.peak_search)
    if strict_steps is not None:
        base["strict_zero_alias_enabled"]=True
    if transition and not path.exists():
        from amplitude_phase_migration_c813950b import import_prefix
        if list(args.out.glob("*_checkpoint.json")):
            raise ValueError("Import a prior verified segment into a separate trajectory output directory")
        journal=import_prefix(parent_bundle,transition,Path(__file__).resolve().parent.parent,
                              prov["source_commit"],phase_mode,recipe,key,engine.grid_id,args.states)
        write(path,journal)
    if path.exists():
        journal=json.loads(path.read_text())
        if transition:
            source_changes=journal.get("numerical_source_transitions",[])
            if not source_changes or source_changes[-1]!=json.loads(transition.read_text()):
                raise ValueError("Existing trajectory has a different source transition")
        if journal["fingerprint"]!=key or journal["recipe"]!=json.loads(json.dumps(recipe)):
            raise ValueError("Checkpoint recipe changed")
        previous=None;previous_entry=None
        for i,t in enumerate(journal["steps"]):
            r=t["record"]
            if not r.get("accepted_step") or (i and r["parent_native_state_sha256"]!=previous):
                raise ValueError("Broken native predecessor chain")
            if t!=stamp_step(t["branch"],r,previous_entry):
                raise ValueError("Changed accepted native step metadata or branch order")
            load_state(args.states,r["state"],model.n)
            load_state(args.states,r["solver_state_before_native_polish"],model.n)
            for candidate in r.get("step_selection",{}).get("candidate_records",[]):
                if candidate["native_stable"] and candidate["state"]["sha256"]!=r["state"]["sha256"]:
                    load_state(args.states,candidate["state"],model.n)
            previous=r["state"]["sha256"];previous_entry=t["entry_sha256"]
    else:
        journal=dict(schema=1,fingerprint=key,recipe=recipe,first_run_id=prov["run_id"],cursor=0,
                     status="native_continuation_running",steps=[],events=[])
    if journal.get("numerical_source_transitions"):
        base["numerical_source_transitions"]=journal["numerical_source_transitions"]
    def commit():
        write(path,journal)
        for branch in ("forward","reverse"):
            rows=[t["record"] for t in journal["steps"] if t["branch"]==branch]
            if rows:
                summary=dict(prov,**base,branch=branch,records=rows,status=journal["status"],run_id=journal["first_run_id"],
                    trajectory_fingerprint=key,nominal_target_angles_deg=[a for leg,a in plan if leg==branch],
                    native_polish_applied_after_compact_continuation=False,native_polish_before_next_angle=True)
                write(args.out/(tag+"_"+branch+".json"),summary)
    added=0
    while journal["cursor"]<len(plan):
        if args.max_new_steps is not None and added>=args.max_new_steps:
            journal["status"]="paused_at_complete_native_step_count";commit();return
        if journal["steps"] and args.max_seconds is not None and time.monotonic()-started>=args.max_seconds:
            journal["status"]="paused_at_complete_native_step_wallclock";commit();return
        branch,target=plan[journal["cursor"]]
        prior=journal["steps"][-1] if journal["steps"] else None
        parent=prior["record"]["state"]["sha256"] if prior else None
        x0=load_state(args.states,prior["record"]["state"],model.n) if prior else (ext[2] if ext else np.zeros(model.n))
        alpha0=prior["record"]["alpha_deg"] if prior else number(start)
        if not prior and ext:
            row=dict(ext[1],state=save_state(args.states,tag+"_external_anchor",x0))
            b=ext[1].get("solver_state_before_native_polish")
            seed=load_state(args.start_states,b,model.n) if b and (args.start_states/b["file"]).is_file() else x0
            row.update(solver_state_before_native_polish=save_state(args.states,tag+"_external_predictor",seed),
                parent_native_state_sha256=anchor["state_sha256"],accepted_step=True,turnaround_alias=False,
                external_original_predictor_unavailable=bool(seed is x0),predictor_kind="external_already_verified_native_equilibrium",
                entry_written_by_run_id=prov["run_id"],native_state_source_commit=ext[0]["source_commit"])
            journal["steps"].append(stamp_step(branch,row,None))
            journal["cursor"]+=1;added+=1;commit();continue
        if prior and prior["branch"]!=branch and abs(target-alpha0)<1e-10:
            row=dict(prior["record"],parent_native_state_sha256=parent,turnaround_alias=True,
                     predictor_kind="same_native_turnaround_state",accepted_step=True,entry_written_by_run_id=prov["run_id"])
            journal["steps"].append(stamp_step(branch,row,prior["entry_sha256"]))
            journal["cursor"]+=1;added+=1;commit();continue
        if phase_mode:
            older=journal["steps"][-2] if len(journal["steps"])>1 else None
            engine.phase_predictor.bind_parent(prior,older,args.states,model.n,load_state)
        alpha=target
        while True:
            name=tag+f"_{len(journal['steps']):04d}_{branch}_a{alpha:.10f}"
            previous_fail=any(v["parent_sha256"]==parent and v["branch"]==branch and v["alpha_deg"]==alpha
                              and v["outcome"]=="subdivide" for v in journal["events"])
            if not previous_fail:
                if strict_steps is None:
                    winner,pool,stage=engine.step(x0,alpha)
                else:
                    winner,pool,stage=strict_steps.advance(prior["record"] if prior else None,x0,alpha)
                candidates=candidate_records(pool,engine,args.states,name,winner)
                if winner is not None:
                    old_c=float(axes(alpha0)[0]@(model.q0+model.A@x0))
                    stage.update(candidate_records=candidates,active_set_changed=bool(prior and
                        winner["rb"]["active_zero"]!=prior["record"]["active_zero"]),
                        C_change_mm=winner["rb"]["control_C_mm"]-old_c,predecessor_rms_mm=winner["distance_mm"],
                        previous_alpha_deg=alpha0,advanced_angle_deg=alpha-alpha0)
                jump=winner is not None and args.refine_jump_fraction is not None and abs(stage["C_change_mm"])>args.refine_jump_fraction*model.C0
                event=winner is not None and (stage["active_set_changed"] or stage["negative_mode_event"] is not None or jump)
                can_split=bool(prior and abs(alpha-alpha0)>=2*args.min_step-1e-10)
                if winner is not None and not (event and can_split):
                    r=make_record(model,winner,stage,args.states,name,parent,alpha)
                    r.update(entry_written_by_run_id=prov["run_id"],native_state_source_commit=prov["source_commit"])
                    if phase_mode:
                        engine.phase_predictor.remember(r,winner["x"],winner.get("H"))
                    journal["steps"].append(stamp_step(branch,r,prior["entry_sha256"] if prior else None))
                    if abs(alpha-target)<1e-10:
                        journal["cursor"]+=1
                    journal["status"]="native_continuation_running";added+=1;commit()
                    print(json.dumps(dict(event="accepted_native_angle",branch=branch,alpha_deg=alpha,C_mm=r["C_mm"],
                                          native_U_J=r["U_J"],state=r["state"]["sha256"],predecessor=parent)),flush=True)
                    break
                outcome="subdivide" if can_split else "unresolved"
                journal["events"].append(dict(branch=branch,alpha_deg=alpha,parent_sha256=parent,target_deg=target,
                                              outcome=outcome,stage=stage,candidates=candidates))
                if not can_split:
                    journal["status"]="unresolved_native_step";commit()
                    raise RuntimeError(f"No accepted native step on {branch} at {alpha:g} degrees")
                commit()
            alpha=number(.5*(alpha+alpha0))
    journal["status"]="complete_native_predecessor_sequence";commit()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("cache","parameters","out","states"):
        p.add_argument("--"+name,required=True,type=Path)
    p.add_argument("--case",required=True);p.add_argument("--level",required=True)
    p.add_argument("--step",type=float,default=7.5);p.add_argument("--min-step",type=float,default=.46875)
    p.add_argument("--window",action="append",nargs=3,type=float,default=[],metavar=("LO","HI","STEP"))
    p.add_argument("--direction",choices=("cycle","forward","reverse"),default="cycle")
    p.add_argument("--end-angle",type=float)
    p.add_argument("--refine-jump-fraction",type=float)
    p.add_argument("--compact-predictor",action="store_true");p.add_argument("--peak-search",action="store_true")
    p.add_argument("--phase-tangent",choices=("refresh","secant"),help="Predict from the previous native ray tangent; choose the cross-segment policy")
    p.add_argument("--phase-parent-bundle",type=Path)
    p.add_argument("--phase-migration-manifest",type=Path)
    p.add_argument("--strict-zero-alias",action="store_true",help="Reuse certified native boundary predecessors over a strictly complementary angle interval")
    p.add_argument("--native-newton-after",type=int,default=2)
    p.add_argument("--energy-tie-J",dest="energy_tie_J",type=float,default=1.e-12)
    p.add_argument("--start-receipt",type=Path);p.add_argument("--start-states",type=Path)
    p.add_argument("--start-index",type=int,default=0);p.add_argument("--max-new-steps",type=int)
    p.add_argument("--max-seconds",type=float);p.add_argument("--expect-fingerprint")
    a=p.parse_args()
    if ((a.max_new_steps is not None and a.max_new_steps<=0) or
        (a.max_seconds is not None and (not np.isfinite(a.max_seconds) or a.max_seconds<=0))):
        raise ValueError("Step and wall-clock budgets must be positive")
    run(a)


if __name__=="__main__":
    main()
