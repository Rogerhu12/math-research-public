"""Inspect continued fixed-C records and correct a candidate local radial fold.

catalog --receipts DIR --out catalog.json
refine --receipts DIR --cache CACHE --states STATES --alpha 60 --size H150
       --mesh 24,32,4,4 --h-bracket LO HI --C-bracket LO_MM HI_MM --out event.json
compare --coarse event1.json --fine event2.json --out comparison.json

The mesh tuple is meridian spans, angular spans, Gauss order, original-knot
stride, optionally radial subdivision and explicit Fourier enrichment order. Candidate checks never infer a
continuum global minimum or monotone release all the way to C=0.
"""
import argparse
import copy
import hashlib
import io
import json
import os
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

import numpy as np
from scipy.optimize import brentq, least_squares

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = ROOT/"parameters"/"amplitude_critical_c813950b.json"


def digest(path):
    with Path(path).open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def dump(path, value):
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(value,indent=2,allow_nan=False)+"\n")
    tmp.replace(path)


def mesh_key(mesh):
    return (int(mesh["n_meridian"]),int(mesh["n_angular"]),int(mesh["quad"]),
            1 if mesh.get("split_source") else int(mesh.get("source_stride",0)),
            int(mesh.get("radial_refine",1)),int(mesh.get("family_order",0)))


def sign(v,tol):
    return 1 if v>tol else -1 if v < -tol else 0


def catalog(paths,cfg):
    profiles,seen = [],set()
    for parent in paths:
        files = (sorted(set(parent.rglob("*_from_A.json")) | set(parent.rglob("*_from_B.json")))
                 if parent.is_dir() else [parent])
        for path in files:
            if path.resolve() in seen:
                continue
            seen.add(path.resolve())
            d = json.loads(path.read_text())
            if not isinstance(d,dict) or d.get("branch")!="fixed" or not d.get("records"):
                continue
            angle = float(d["records"][0]["alpha_deg"])
            e = np.array([np.cos(np.deg2rad(2*angle)),np.sin(np.deg2rad(2*angle))])
            samples = []
            for r in sorted(d["records"],key=lambda p:p["fraction"]):
                native = r.get("native_readback",{})
                src = native.get("status")=="completed_independent_readback"
                force = float(np.dot(e,[native["dU_dqx_N"],native["dU_dqy_N"]])) if src else None
                valid = bool(r.get("converged") and r.get("stable_fixed_C") and
                             r.get("projected_gradient_dual_norm",float("inf"))<=
                             d.get("parameters",{}).get("stationarity_tolerance",2e-5))
                samples.append(dict(C_mm=r["C_mm"],fraction=r["fraction"],section_force_N=r["dU_dC_N"],
                    solver_force_N=r.get("solver_dU_dC_N",r["dU_dC_N"]),
                    solver_U_J=r.get("solver_U_J",r["U_J"]),native_polished=bool(r.get("native_polish")),
                    native_force_N=force,stable_stationary=valid,state=r.get("state"),
                    conditional_inertia=r.get("section_inertia"),U_J=r["U_J"]))
            f = lambda v:v["section_force_N"]
            roots,zeros,negative = [],[],[]
            for rec in samples:
                if rec["stable_stationary"] and sign(f(rec),cfg["force_tolerance_N"])==0:
                    zeros.append(rec["C_mm"])
                inertia = rec.get("conditional_inertia") or {}
                if (inertia.get("negative") or 0)>0:
                    negative.append(dict(C_mm=rec["C_mm"],inertia=inertia))
            for a,b in zip(samples,samples[1:]):
                if not a["stable_stationary"] or not b["stable_stationary"]:
                    continue
                sa,sb = [sign(f(v),cfg["force_tolerance_N"]) for v in (a,b)]
                if sa*sb < 0:
                    roots.append(dict(C_interval_mm=[a["C_mm"],b["C_mm"]],
                          type="radial_minimum" if sa<0 else "radial_maximum",
                          native_sign_agreement=(None if any(v["native_force_N"] is None for v in (a,b))
                              else all(sign(f(v),cfg["force_tolerance_N"])==
                                       sign(v["native_force_N"],cfg["force_tolerance_N"]) for v in (a,b)))))
            for a,b,c in zip(samples,samples[1:],samples[2:]):
                if not all(v["stable_stationary"] for v in (a,b,c)):
                    continue
                sa,sb,sc=[sign(f(v),cfg["force_tolerance_N"]) for v in (a,b,c)]
                if sb==0 and sa*sc<0:
                    roots.append(dict(C_interval_mm=[a["C_mm"],c["C_mm"]],
                                      type="radial_minimum" if sa<0 else "radial_maximum",
                                      sampled_zero_at_mm=b["C_mm"],native_sign_agreement=None))
            roots.sort(key=lambda r:np.mean(r["C_interval_mm"]))
            low=samples[0]
            boundary=None
            if abs(low["fraction"])<1e-8:
                boundary=dict(solver_force_N=f(low),native_force_N=low["native_force_N"],
                              first_order=sign(f(low),cfg["force_tolerance_N"]),
                              weak_boundary_requires_radial_second_variation=abs(f(low))<=cfg["force_tolerance_N"])
            profiles.append(dict(receipt=str(path),receipt_sha256=digest(path),source_commit=d.get("source_commit"),
                run_id=d.get("run_id"),size=d["size"],h_mm=float(d["h_mm"]),alpha_deg=angle,
                native_quadrature=d.get("parameters",{}).get("native_quadrature"),
                mesh=list(mesh_key(d["mesh"])),frame=d["mesh"].get("frame",d.get("frame","area_eckart")),level=d["level"],level_order=d.get("level_order"),direction=d.get("continuation_direction"),
                roots=roots,sampled_zero_force_C_mm=zeros,negative_conditional_samples=negative,
                boundary=boundary,samples=samples))
    groups=defaultdict(list)
    for p in profiles:
        groups[(p["size"],p["alpha_deg"],tuple(p["mesh"]),p["direction"],p["frame"],json.dumps(p.get("native_quadrature"),sort_keys=True))].append(p)
    candidates=[]
    for key,ps in groups.items():
        # Replicates at the same h are separate receipts, not a thickness bracket.
        ps.sort(key=lambda p:p["h_mm"])
        for i,a in enumerate(ps):
            heavier=[p for p in ps[i+1:] if p["h_mm"]>a["h_mm"]]
            if not heavier:
                continue
            for b in (p for p in heavier if p["h_mm"]==heavier[0]["h_mm"]):
                for src,other in ((a,b),(b,a)):
                    roots=src["roots"]
                    for left,right in zip(roots,roots[1:]):
                        if left["type"]==right["type"]:
                            continue
                        # Only pairs sharing an interior amplitude interval are
                        # candidates for disappearance into a local fold.
                        bounds=[left["C_interval_mm"][0],right["C_interval_mm"][1]]
                        present=lambda p:[r for r in p["roots"] if
                            r["C_interval_mm"][0]<bounds[1] and r["C_interval_mm"][1]>bounds[0]]
                        coverage=[r for r in other["samples"] if r["stable_stationary"]]
                        if len(present(other))>=2 or not coverage:
                            continue
                        if min(v["C_mm"] for v in coverage)>bounds[0]+1e-6 or max(v["C_mm"] for v in coverage)<bounds[1]-1e-6:
                            continue
                        candidates.append(dict(size=key[0],alpha_deg=key[1],mesh=list(key[2]),direction=key[3],frame=key[4],native_quadrature=json.loads(key[5]),
                            h_interval_mm=[a["h_mm"],b["h_mm"]],C_interval_mm=bounds,
                            pair_at_h_mm=src["h_mm"],upper_root=right["type"],receipt=src["receipt"],
                            other_receipt=other["receipt"],kind="sampled_pair_count_change_only"))
    return dict(profiles=profiles,possible_radial_fold_windows=candidates,
                natural_A_at_0_and_180="global zero energy at C0 for all h>0; no finite collapse thickness on that state",
                qualification="missing sign changes on sampled C intervals do not exclude unsampled roots, touching roots, transverse events or disconnected branches")


def parse_mesh(s):
    key=tuple(int(x) for x in s.split(","))
    if len(key)==4:
        key=key+(1,)
    if len(key)==5:
        key=key+(0,)
    if len(key)!=6:
        raise argparse.ArgumentTypeError("mesh is n,m,quad,source_stride[,radial_refine[,family_order]]")
    return key


class BranchFailure(Exception):
    pass


class Corrector:
    def __init__(self,args,cfg,candidate,profile):
        from amplitude_free_spline import FreeShell
        from run_amplitude import provenance
        self.args,self.cfg,self.profile=args,cfg,profile
        source_doc=json.loads(Path(profile["receipt"]).read_text())
        source_params=source_doc.get("parameters",{})
        source_mesh=source_doc["mesh"]
        self.quad_config=source_params.get("native_quadrature")
        self.rb=dict(order=source_params.get("readback_gauss",cfg["independent_readback"]["order"]),
                     n_angle=source_params.get("readback_n_angle",cfg["independent_readback"]["n_angle"]))
        self.h0,self.h1=args.h_bracket
        self.c0,self.c1=args.C_bracket
        n,m,g,stride,radial,family=args.mesh
        hseed=profile["h_mm"]
        self.frame=profile.get("frame","area_eckart")
        frame_options={} if self.frame=="area_eckart" else {"frame":self.frame}
        frame_options.update({key:source_mesh[key] for key in ("gauge_n_angle","control_n_angle")
                              if source_mesh.get(key) is not None})
        self.base=getattr(args,"prepared_seed_model",None)
        if self.base is None:
            self.base=FreeShell(args.cache,args.size,hseed,n,m,quad=g,source_stride=stride,
                                radial_refine=radial,family_order=family,**frame_options)
        recorded_signature=source_doc["records"][0].get("control_signature")
        if recorded_signature is not None and recorded_signature!=self.base.control_signature:
            raise BranchFailure("source and replay use different gauge or equatorial sampling")
        if getattr(self.base,"frame","area_eckart")!=self.frame:
            raise BranchFailure("constructed body frame differs from the recorded seed")
        self.initial_ch=(candidate.get("seed_C_mm"),candidate.get("seed_h_mm")) if candidate else (None,None)
        if getattr(args,"restart_ch",None) is not None:
            self.initial_ch=args.restart_ch
        self.prov=provenance(args.parameters,args.cache)
        self.prov["script_sha256"]["scripts/"+Path(__file__).name]=digest(__file__)
        if getattr(args,"native_jacobian",False):
            module=Path(__file__).with_name("amplitude_fold_jacobian_c813950b.py")
            self.prov["script_sha256"]["scripts/"+module.name]=digest(module)
        if getattr(args,"positive_scale_h_mm",None):
            mod=Path(__file__).with_name("amplitude_fold_scale_c813950b.py")
            self.prov["script_sha256"]["scripts/"+mod.name]=digest(mod)
        self.prov.update(control_signature=getattr(self.base,"control_signature",None),
                         native_quadrature=self.quad_config,readback=self.rb,
                         seed_receipt=profile["receipt"],seed_receipt_sha256=profile["receipt_sha256"],
                         seed_source=profile["source_commit"],seed_run=profile["run_id"])
        self.cache={}
        self.responses={}
        self.native_metric=None
        self.jacobians={}
        self.latest_tangent=None
        self.records=[]
        seed=min((v for v in profile["samples"] if v["stable_stationary"]),
                 key=lambda v:abs(v["C_mm"]-.5*(self.c0+self.c1)))
        if not seed.get("state"):
            raise BranchFailure("missing source state identity")
        sf = args.states/seed["state"]["file"]
        if sf.is_file() and digest(sf)==seed["state"]["sha256"]:
            self.seed=np.load(sf,allow_pickle=False)
            mode="exact_source_state"
        else:
            # Replay the actual sweep up to that fraction using its own solver
            # settings. Save and identify the resulting state independently.
            from amplitude_orientation import check_fixed_minimum
            from run_amplitude import save
            doc=json.loads(Path(profile["receipt"]).read_text())
            old=doc["parameters"]
            x=None
            for r in doc["records"]:
                x,rr=self.base.solve(args.alpha,r["fraction"],initial=x,
                          maxiter=old.get("maxiter",90),tolerance=old.get("stationarity_tolerance",2e-5))
                if old.get("check_stability",True):
                    x,rr=check_fixed_minimum(self.base,x,args.alpha,r["fraction"],
                          tolerance=old.get("stationarity_tolerance",2e-5),max_escapes=old.get("max_negative_escapes",4))
                if not rr.get("converged") or not rr.get("stable_fixed_C",True):
                    raise BranchFailure("replayed seed path failed")
                if abs(r["fraction"]-seed["fraction"])<=1e-12:
                    break
            if (abs(rr["U_J"]-seed["solver_U_J"])>max(1e-8,2e-5*abs(seed["solver_U_J"])) or
                abs(rr["dU_dC_N"]-seed["solver_force_N"])>max(.002,2e-4*abs(seed["solver_force_N"]))):
                raise BranchFailure("source compact seed energy or reaction differs on replay")
            if seed.get("native_polished"):
                from amplitude_native_polish import polish_many
                ctrl=dict(kind="fixed",alpha_deg=args.alpha,fraction=seed["fraction"])
                xs,records,audits=polish_many(self.base,[x],[ctrl],cache=args.cache,
                    order=old.get("readback_gauss",4),n_angle=old.get("readback_n_angle",256),
                    tolerance=old.get("stationarity_tolerance",2e-5),
                    max_steps=old.get("native_polish_max_steps",8),stability=True,
                    **({"quadrature_config":self.quad_config} if self.quad_config is not None else {}))
                nr,au=records[0],audits[0]
                if (not au.get("native_stationarity_pass") or not au.get("stable_computed_tangent")
                    or abs(nr["U_J"]-seed["U_J"])>max(1e-8,2e-5*abs(seed["U_J"]))
                    or abs(nr["radial_force_N"]-seed["section_force_N"])>
                        max(.002,2e-4*abs(seed["section_force_N"]))):
                    raise BranchFailure("native seed energy, reaction or stability differs on replay")
                x=xs[0]
            self.seed=x
            self.prov["replayed_seed"]=save(args.states,"critical_replay_"+args.out.stem,x)
            mode="verified_numerical_replay"
        self.prov.update(seed_mode=mode,source_state=seed["state"],seed_C_mm=seed["C_mm"],seed_h_mm=hseed)
        self.origin=(seed["C_mm"],hseed)
        self.anchors={self.origin:self.seed}
        for r in profile["samples"]:
            info=r.get("state") or {}
            filename=info.get("file")
            if not filename or not r["stable_stationary"]:
                continue
            path=args.states/filename
            if path.is_file() and digest(path)==info["sha256"]:
                self.anchors[(r["C_mm"],hseed)]=np.load(path,allow_pickle=False)

    @lru_cache(maxsize=2)
    def model(self,h):
        # The discrete trial space, geometry, body frame and control rows are
        # thickness independent. Only material weights and their tangents differ.
        m=copy.copy(self.base)
        ratio=h/self.base.h_mm
        m.h_mm=h
        m._last_hessian=None
        m._fixed_minimum=None
        m.cm=self.base.cm*ratio
        m.cb=self.base.cb*ratio**3
        for name in ("reference_hessian","_reference_solve"):
            m.__dict__.pop(name,None)
        return m

    def section(self,c,h):
        from amplitude_stability import section_diagnostics,stable_tangent,lowest_mode
        key=(float(c),float(h))
        if key in self.cache:
            return self.cache[key]
        m=self.model(float(h))
        href=getattr(self.args,"positive_scale_h_mm",None)
        # A reference bending force scales as h^3 and its dual norm as h^(3/2).
        # Tighten the absolute native gate below the observed parent thickness.
        tol=self.cfg["stationarity_tolerance"]*(min(1.,(h/href)**1.5) if href else 1.)
        resume=getattr(self.args,"resume_section",None)
        restored=None
        if resume is not None:
            found=resume(float(c),float(h),getattr(self,"section_stage","radial_corrector"),m)
            if found is not None:
                if not found[1].get("revalidate_native",False) and href:
                    ref=found[1].get("native_reference_audit",{})
                    if (found[1].get("native_tolerance")!=tol or found[1]["projected_residual"]>tol
                            or not 0<=ref.get("dual",float("inf"))<=tol
                            or ref.get("state_sha256")!=found[1].get("native_tangent_state_sha256")):
                        raise BranchFailure("cached field lacks both same-state thickness-scaled dual checks")
                if found[1].get("revalidate_native",False):
                    restored=found
                else:
                    self.cache[key]=found
                    self.records.append(found[1])
                    return found
        points=list(self.cache)+list(self.anchors)
        def distance(p):
            return ((p[0]-c)/(self.c1-self.c0))**2+((p[1]-h)/max(1e-10,self.h1-self.h0))**2
        near=min(points,key=distance)
        native=getattr(self.args,"native",False)
        if native and self.cache:
            near_native=min(self.cache,key=distance)
            if distance(near_native)<=.35**2:
                near=near_native
        seed=self.cache[near][0] if near in self.cache else self.anchors[near]
        target=m.target(self.args.alpha,c/m.C0)
        projected=bool(native and near in self.cache)
        same_anchor=(near in self.anchors and near[1]==h and abs(near[0]-c)<1e-9 and
                     np.max(np.abs(m.constraints@seed-target))<1e-9)
        direct_native=native and (restored is not None or projected or same_anchor)
        initializer="compact_equilibrium"
        if direct_native:
            if restored is not None:
                x=restored[0].copy()
                initializer="archived_native_field_for_current_physics_check"
            else:
                x=seed.copy()
                response=self.responses.get(near)
                if projected and response is not None and np.array_equal(response[0],seed):
                    x+=response[1]*(c-near[0])
                    initializer="native_fixed_C_sensitivity"
                else:
                    initializer="projected_native_neighbour" if projected else "exact_anchor"
            x+=m._orth_correct@(target-m.constraints@x)
            r=m.record(x,self.args.alpha,c/m.C0)
            if not np.isfinite(r["U_J"]) or r["min_area_ratio"]<=0 or not r.get("frame_proper",True):
                direct_native=False
                initializer="compact_fallback_after_invalid_predictor"
        if not direct_native:
            x,r=m.solve(self.args.alpha,c/m.C0,initial=seed,maxiter=self.cfg["max_fixed_iterations"],
                        tolerance=self.cfg["stationarity_tolerance"])
        rec=dict(C_mm=float(c),h_mm=float(h),force_N=float(r["dU_dC_N"]),U_J=r["U_J"],
                 initializer=initializer,projected_residual=r["projected_gradient_dual_norm"],constraint_inf=r["constraint_inf"])
        rec.update({k:r[k] for k in ("Um_J","Ub_J") if k in r})
        self.records.append(rec)
        def proper(rec):
            if "frame_proper" in rec:
                return bool(rec["frame_proper"])
            return self.frame=="area_eckart" and rec.get("gauge_covariance_min_eig_mm2",0)>0
        if (not direct_native and not r["converged"]) or r["min_area_ratio"]<=0 or not proper(r):
            raise BranchFailure("conditional solve failed on candidate branch")
        if getattr(self.args,"native",False):
            from amplitude_native_polish import polish_many
            rb=self.rb
            if href and self.native_metric is None:
                from amplitude_native_reference_c813950b import NativeFixedMetric
                self.native_metric=NativeFixedMetric(self.base,rb["order"],rb["n_angle"],self.quad_config)
                self.prov["native_fixed_reference"]=self.native_metric.receipt
            ctrl=dict(kind="fixed",alpha_deg=self.args.alpha,fraction=c/m.C0)
            xs,natives,audits,tangents=polish_many(m,[x],[ctrl],cache=self.args.cache,order=rb["order"],
                    n_angle=rb["n_angle"],tolerance=tol,max_steps=8,
                    stability=True,return_tangents=True,final_peak_search=False,native_newton_after=2,
                    fixed_native_metric=self.native_metric,
                    **({"quadrature_config":self.quad_config} if self.quad_config is not None else {}))
            x,nat,audit=xs[0],natives[0],audits[0]
            rec.update(U_J=nat["U_J"],Um_J=nat["Um_J"],Ub_J=nat["Ub_J"],force_N=nat["radial_force_N"],
                       projected_residual=nat["projected_gradient_dual_norm"],
                       native_stationarity_pass=audit["native_stationarity_pass"],native_tolerance=tol,
                       native_newton_directions=audit.get("native_newton_directions",0),
                       energy_and_tangent="original_span",final_peak_search=False,
                       native_quadrature_identity=nat.get("native_quadrature_identity"))
            if self.native_metric is not None:
                rec["native_reference_audit"]=nat["native_reference_audit"]
                if max(rec["projected_residual"],rec["native_reference_audit"]["dual"])>tol:
                    raise BranchFailure("one of the two original-gradient dual checks exceeds the section tolerance")
            shape=m.record(x,self.args.alpha,c/m.C0)
            if nat["min_area_ratio"]<=0 or not proper(shape):
                raise BranchFailure("invalid area or body frame after native correction")
            if not audit["native_stationarity_pass"]:
                raise BranchFailure("independent original-span fixed-C stationarity unresolved")
            H=tangents[0]
            if H is None:
                raise BranchFailure("native tangent unavailable after correction")
            if self.quad_config is not None and (not rec["native_quadrature_identity"] or
                    audit.get("hessian_quadrature_identity")!=rec["native_quadrature_identity"]):
                raise BranchFailure("native Hessian and gradient have different quadrature identity")
        else:
            H=m.hessian(x)
            rec["energy_and_tangent"]="solver_quadrature"
        try:
            diag=section_diagnostics(H,m.G,m.A,self.args.alpha,m.reference_hessian,spectrum=False,return_response=native)
            inertia=diag["section_inertia"]
        except (ArithmeticError,RuntimeError,ValueError):
            inertia=stable_tangent(H,m.constraints,m.reference_hessian)
            rec["section_inertia"]=inertia
            raise BranchFailure("singular or unresolved fixed-C section; possible transverse event")
        rec["section_inertia"]=inertia
        if inertia["negative"] or inertia["near_zero"]:
            v,_=lowest_mode(H,m.constraints,m.reference_hessian,need_vector=False)
            rec["smallest_conditional_mode"]=v
            raise BranchFailure("conditional tangent lost positivity; classify transverse event independently")
        if not inertia.get("full_inertia_checked") or inertia.get("positive")!=m.n-m.constraints.shape[0]:
            raise BranchFailure("complete conditional tangent inertia unresolved at the selected section")
        rec["k_N_per_mm"]=float(diag["d2U_dC2_N_per_mm"])
        if native:
            from amplitude_native_reference_c813950b import sparse_sha,state_sha
            rec.update(native_tangent_state_sha256=state_sha(x),native_tangent_sha256=sparse_sha(H),
                       native_tangent_quadrature_identity=audit.get("hessian_quadrature_identity"))
            self.responses[key]=(x.copy(),diag["dX_dC"])
            if getattr(self.args,"native_jacobian",False):
                self.latest_tangent=(key,x.copy(),H)
        if restored is not None:
            rec["archived_native_recheck"]=dict(archive_state=restored[1]["archive_state"],
                    delta_U_J=rec["U_J"]-restored[1]["U_J"],delta_force_N=rec["force_N"]-restored[1]["force_N"],
                    delta_k_N_per_mm=rec["k_N_per_mm"]-restored[1]["k_N_per_mm"])
        if abs(c)<=1e-9*m.C0:
            force_source=nat if getattr(self.args,"native",False) else r
            rec["q_reaction_N"]=[float(force_source["dU_dqx_N"]),float(force_source["dU_dqy_N"])]
            rec["q_hessian_N_per_mm"]=diag["d2U_dq2_N_per_mm"]
        # Optional strength of a branch jump, in physical mm, for the evidence.
        rec["continuation_stage"]=getattr(self,"section_stage","radial_corrector")
        if self.cache:
            disp=(m.position_basis@(x-seed)).reshape(-1,3)
            rec["rms_step_mm"]=float(np.sqrt(np.average(np.sum(disp*disp,axis=1),weights=m.w)))
        self.cache[key]=x,rec
        callback=getattr(self.args,"section_finished",None)
        if callback is not None:
            callback(x,rec,self.prov)
        return x,rec

    def native_jacobian(self,c,h,dc,dh):
        from amplitude_fold_jacobian_c813950b import reduced_jacobian
        from amplitude_native_tangent import native_hessian_many
        from amplitude_stability import section_diagnostics
        key=(float(c),float(h))
        x,r=self.section(c,h)
        serialized=io.BytesIO()
        np.save(serialized,x,allow_pickle=False)
        state_sha=hashlib.sha256(serialized.getbuffer()).hexdigest()
        cached=self.jacobians.get(key)
        if cached is not None and cached[1].get("state_npy_sha256")==state_sha:
            return cached
        m=self.model(float(h))
        if (self.latest_tangent is not None and self.latest_tangent[0]==key
                and np.array_equal(self.latest_tangent[1],x)):
            H=self.latest_tangent[2]
        else:
            H=native_hessian_many(m,[x],cache=self.args.cache,order=self.rb["order"],
                                n_angle=self.rb["n_angle"],quadrature_config=self.quad_config)[0]
            self.latest_tangent=(key,x.copy(),H)
        stored_response=self.responses.get(key)
        if stored_response is None or not np.array_equal(stored_response[0],x):
            diag=section_diagnostics(H,m.G,m.A,self.args.alpha,m.reference_hessian,spectrum=False,return_response=True)
            v=diag["dX_dC"]
            if abs(diag["d2U_dC2_N_per_mm"]-r["k_N_per_mm"])>self.cfg["curvature_tolerance_N_per_mm"]:
                raise ArithmeticError("archived curvature differs from the restored original-span Hessian")
            self.responses[key]=(x.copy(),v)
        else:
            v=stored_response[1]
        step=dc*self.cfg["fd_fraction_of_window"]
        values,audit=reduced_jacobian(m,x,v,H,r["k_N_per_mm"],step,self.rb["order"],self.rb["n_angle"],self.quad_config)
        a,b=values
        d=np.array([dc,dh])
        highest=np.maximum(np.abs(b[1])*d,self.cfg["curvature_tolerance_N_per_mm"])
        ratio=np.abs(a[1]-b[1])*d/highest
        audit.update(C_mm=c,h_mm=h,state_npy_sha256=state_sha,
                     control_signature=m.control_signature,relative_half_step_change=ratio.tolist(),
                     derivative_step_pass=bool(np.all(ratio<=self.cfg["derivative_relative_gate"])))
        if r.get("native_quadrature_identity") and r["native_quadrature_identity"]!=audit["native_quadrature_identity"]:
            raise ArithmeticError("fold Jacobian and constrained equilibrium use different original-span quadratures")
        self.jacobians[key]=b,audit
        return b,audit

    def verify_full_connection(self,h,c_min):
        """Independently descend in C from the prescribed full field on the pair side."""
        from amplitude_orientation import check_fixed_minimum
        m=self.model(float(h))
        target=self.cache[(float(c_min),float(h))][0]
        x,rec=m.solve(self.args.alpha,1.,initial=None,tolerance=self.cfg["stationarity_tolerance"],
                      maxiter=self.cfg["max_fixed_iterations"])
        x,rec=check_fixed_minimum(m,x,self.args.alpha,1.,tolerance=self.cfg["stationarity_tolerance"],max_escapes=4)
        if not rec.get("converged") or not rec.get("stable_fixed_C"):
            return dict(passed=False,reason="could not establish independent full-amplitude equilibrium")
        previous,anchors,responses=self.cache,self.anchors,self.responses
        self.cache={}
        self.responses={}
        self.section_stage="independent_full_amplitude_connection"
        self.anchors={(m.C0,h):x}
        checks=[]
        try:
            n=max(2,int(np.ceil((m.C0-c_min)/(.05*m.C0))))
            for c in np.linspace(m.C0,c_min,n+1):
                v,obs=self.section(float(c),h)
                checks.append(dict(C_mm=float(c),force_N=obs["force_N"],k_N_per_mm=obs["k_N_per_mm"],
                                   U_J=obs["U_J"],section_inertia=obs["section_inertia"]))
            disp=(m.position_basis@(v-target)).reshape(-1,3)
            rms=float(np.sqrt(np.average(np.sum(disp*disp,axis=1),weights=m.w)))
            return dict(passed=bool(rms<=2e-4*m.C0 and min(o["force_N"] for o in checks)>=-self.cfg["force_tolerance_N"]),
                    h_mm=h,max_fraction_step=.05,rms_return_mm=rms,rms_gate_mm=2e-4*m.C0,points=checks,
                    scope="same field recovered from full amplitude; inward slope sign checked at sampled sections")
        finally:
            self.cache,self.anchors,self.responses=previous,anchors,responses
            self.section_stage="radial_corrector"

    def fold(self):
        from amplitude_readback import readback_many
        from run_amplitude import save
        cfg=self.cfg
        dc,dh=self.c1-self.c0,self.h1-self.h0
        def coords(z):
            if getattr(self.args,"pinned_restart",False) and np.array_equal(z,z0):
                return self.initial_ch
            return self.c0+dc*z[0],self.h0+dh*z[1]
        href=getattr(self.args,"positive_scale_h_mm",None)
        from amplitude_fold_scale_c813950b import normalized_system
        def scaled(z):
            c,h=coords(z)
            _,r=self.section(c,h)
            if href:
                return normalized_system(r["force_N"],r["k_N_per_mm"],h,href,dc)
            return np.array([r["force_N"],dc*r["k_N_per_mm"]])
        delta=cfg["fd_fraction_of_window"]
        def jac(z):
            if getattr(self.args,"native_jacobian",False):
                jj,audit=self.native_jacobian(*coords(z),dc,dh)
                if audit["derivative_step_pass"]:
                    if href:
                        c,h=coords(z)
                        _,r=self.section(c,h)
                        _,physical=normalized_system(r["force_N"],r["k_N_per_mm"],h,href,dc,jj)
                        return physical*np.array([dc,dh])
                    return np.array([1.,dc])[:,None]*jj*np.array([dc,dh])
                audit["fallback"]="outer Jacobian recomputed from independently relaxed section differences"
            columns=[]
            for i in range(2):
                zp,zm=z.copy(),z.copy()
                zp[i]=min(1.,z[i]+delta)
                zm[i]=max(0.,z[i]-delta)
                columns.append((scaled(zp)-scaled(zm))/(zp[i]-zm[i]))
            return np.stack(columns,axis=1)
        init=getattr(self,"initial_ch",(None,None))
        z0=[.5,.5] if None in init else np.asarray([(init[0]-self.c0)/dc,(init[1]-self.h0)/dh])
        if getattr(self.args,"pinned_restart",False):
            if None in init or min(*z0,*(1.-z0))<=1e-8:
                raise BranchFailure("the archived restart section must be interior to its positive search window")
        else:
            z0=np.clip(z0,.01,.99)
        archived=getattr(self.args,"certify_archived_center",None)
        if archived is None:
            fit=least_squares(scaled,z0,bounds=([0.,0.],[1.,1.]),jac=jac,
                              max_nfev=cfg["max_corrector_evaluations"],ftol=1e-11,xtol=1e-10,gtol=1e-10)
        else:
            from types import SimpleNamespace
            pair_ch=tuple(self.initial_ch)
            if (not getattr(self.args,"native",False) or not getattr(self.args,"pinned_restart",False)
                    or tuple(archived["C_h_mm"])!=pair_ch or pair_ch not in self.cache
                    or len(archived["parent_event_sha256"])!=64 or
                    self.cache[pair_ch][1].get("native_tangent_state_sha256")!=archived["qualified_center_sha256"]):
                raise ValueError("fixed-coordinate verification requires an identified requalified native parent")
            # The previously fitted controls are tested at every original fold gate.
            # Leave their fit untouched so all eight archived perturbations stay comparable.
            fit=SimpleNamespace(x=z0,nfev=0)
        c,h=coords(fit.x)
        x,r=self.section(c,h)
        result=dict(corrector_evaluations=int(fit.nfev),C_mm=float(c),h_mm=float(h),
                    force_N=r["force_N"],k_N_per_mm=r["k_N_per_mm"],section_inertia=r["section_inertia"])
        if archived is not None:
            result["archived_center_verification"]=dict(archived)
        force_factor=min(1.,h/href) if href else 1.
        if href:
            result.update(positive_scale_h_mm=href,optimization_residual_N=scaled(fit.x).tolist(),
                          inner_tolerance=r["native_tolerance"])
        if (abs(r["force_N"])>force_factor*cfg["force_tolerance_N"] or abs(r["k_N_per_mm"])>force_factor*cfg["curvature_tolerance_N_per_mm"]
            or min(*fit.x,*(1.-fit.x))<=2*delta or c<=0):
            result["status"]="no_verified_interior_radial_fold"
            return result
        def derivatives(step):
            _,cm=self.section(c-step*dc,h)
            _,cp=self.section(c+step*dc,h)
            _,hm=self.section(c,h-step*dh)
            _,hp=self.section(c,h+step*dh)
            return np.array([(cp["k_N_per_mm"]-cm["k_N_per_mm"])/(2*step*dc),
                             (hp["force_N"]-hm["force_N"])/(2*step*dh)])
        d1,d2=derivatives(delta),derivatives(delta/2)
        dif=np.abs(d2-d1)/np.maximum(np.abs(d2),1e-30)
        Kc,Fh=d2
        result.update(dk_dC_N_per_mm2=float(Kc),dforce_dh_N_per_mm=float(Fh),
                      derivative_step_relative_change=dif.tolist(),
                      state=save(self.args.states,"critical_"+self.args.out.stem,x))
        if getattr(self.args,"native_jacobian",False):
            j,audit=self.native_jacobian(c,h,dc,dh)
            # These are independent re-equilibrated differences in C and h.
            shifts=[self.section(c,h+si*.5*delta*dh)[1]["k_N_per_mm"] for si in (-1,1)]
            kh=(shifts[1]-shifts[0])/(delta*dh)
            calculated=np.array([j[1,0],j[0,1],j[1,1]])
            observed=np.array([Kc,Fh,kh])
            dscale=np.array([dc**2,dh,dc*dh])
            ratio=abs(calculated-observed)*dscale/np.maximum(abs(observed)*dscale,cfg["force_tolerance_N"])
            result["native_directional_jacobian_check"]=dict(audit,independent=[float(v) for v in observed],
                           relative_differences=ratio.tolist(),source="actual original-span re-equilibrated sections")
            if (not audit["derivative_step_pass"] or max(ratio)>cfg["derivative_relative_gate"]):
                result["status"]="candidate_directional_jacobian_or_equilibrated_difference_unresolved"
                return result
        if np.any(dif>cfg["derivative_relative_gate"]) or min(abs(Kc)*dc**2,abs(Fh)*dh)<=cfg["force_tolerance_N"]:
            result["status"]="degenerate_or_unresolved_force_root"
            return result
        # Local normal form predicts real roots on just one side. Check their
        # actual forces and curvatures, not only the sign of this prediction.
        side=-np.sign(Fh/Kc)
        step=min(.05*dh,.3*(h-self.h0),.3*(self.h1-h),
                 .5*abs(Kc/Fh)*(.35*min(c-self.c0,self.c1-c))**2)
        if step<=0:
            result["status"]="missing_two_sided_thickness_room"
            return result
        hp=h+side*step
        hm=h-side*step
        reach=1.75*np.sqrt(2*abs(Fh/Kc)*step)
        cm,cp=c-reach,c+reach
        def forces(test_h):
            return [self.section(t,test_h)[1]["force_N"] for t in (cm,c,cp)]
        fp,fm=forces(hp),forces(hm)
        result.update(double_root_side_probe_h_mm=float(hp),opposite_probe_h_mm=float(hm),
                      probe_C_mm=[float(cm),float(c),float(cp)],pair_side_forces_N=fp,
                      opposite_side_forces_N=fm)
        if not (fp[0]*fp[1]<0 and fp[1]*fp[2]<0 and fm[0]*fm[1]>0 and fm[1]*fm[2]>0):
            result["status"]="fold_equations_met_but_two_sided_root_pattern_unresolved"
            return result
        pair=[]
        for a,b in ((cm,c),(c,cp)):
            root=brentq(lambda t:self.section(t,hp)[1]["force_N"],a,b,xtol=1e-7)
            v,obs=self.section(root,hp)
            pair.append(dict(C_mm=float(root),U_J=obs["U_J"],force_N=obs["force_N"],
                             k_N_per_mm=obs["k_N_per_mm"],section_inertia=obs["section_inertia"],
                             state=save(self.args.states,"critical_"+self.args.out.stem+"_pair"+str(len(pair)),v)))
        result["verified_pair"]=pair
        if pair[0]["k_N_per_mm"]*pair[1]["k_N_per_mm"]>=0:
            result["status"]="two_roots_without_opposite_radial_stability"
            return result
        high_min=pair[1]["k_N_per_mm"]>0
        minimum,saddle=(pair[1],pair[0]) if high_min else (pair[0],pair[1])
        result["local_barrier_J"]=saddle["U_J"]-minimum["U_J"]
        result["larger_C_root_is_minimum"]=bool(high_min)
        result["pair_disappears_as_h_increases"]=bool(side<0)
        m=self.model(float(h))
        rb=getattr(self,"rb",cfg["independent_readback"])
        qcfg=getattr(self,"quad_config",None)
        kwargs=dict(cache=self.args.cache,order=rb["order"],n_angle=rb["n_angle"],
                    **({"quadrature_config":qcfg} if qcfg is not None else {}))
        native=readback_many(m,[x],**kwargs)[0]
        if getattr(self.args,"verify_full_connection",False):
            pair_states=[self.cache[(float(q["C_mm"]),float(hp))][0] for q in pair]
            pair_native=readback_many(self.model(float(hp)),pair_states,
                    controls=[dict(kind="fixed",alpha_deg=self.args.alpha,fraction=q["C_mm"]/m.C0) for q in pair],**kwargs)
            def peak_receipt(n):
                names=("U_J","Um_J","Ub_J","min_area_ratio","mid_peak_pct","face_peak_pct",
                       "native_quadrature_identity","native_peak_grid_identity","native_peak_search_performed",
                       "projected_gradient_dual_norm","dU_dqx_N","dU_dqy_N")
                return {k:n[k] for k in names}
            result["fold_final_readback"]=peak_receipt(native)
            for q,n in zip(pair,pair_native):
                q["final_readback"]=peak_receipt(n)
                if (not n["native_peak_search_performed"] or abs(n["radial_force_N"])>cfg["force_tolerance_N"]
                       or n["projected_gradient_dual_norm"]>cfg["stationarity_tolerance"]):
                    result["status"]="opposite_stability_root_failed_independent_readback"
                    return result
        theta=np.deg2rad(2*self.args.alpha)
        Fn=float(native["dU_dqx_N"]*np.cos(theta)+native["dU_dqy_N"]*np.sin(theta))
        result["native"]=dict(force_N=Fn,projected_residual=native["projected_gradient_dual_norm"],
                              U_J=native["U_J"],order=rb["order"],n_angle=rb["n_angle"])
        native_ok=(abs(Fn)<=cfg["force_tolerance_N"] and
                   native["projected_gradient_dual_norm"]<=cfg["stationarity_tolerance"])
        # At a fold K=0, so the relative error of a single K is meaningless.
        # Compare Schur K against two native force secants in N/mm at the same
        # center. The derivative-of-K gate above independently tests nondegeneracy.
        fd=[]
        for ds in (delta,delta/2):
            left=self.section(c-ds*dc,h)[1]["force_N"]
            right=self.section(c+ds*dc,h)[1]["force_N"]
            fd.append(float((right-left)/(2*ds*dc)))
        result["force_secant_K_N_per_mm"]=fd
        secant_ok=max(abs(fd[1]-r["k_N_per_mm"]),abs(fd[1]-fd[0])/3)<=cfg["curvature_tolerance_N_per_mm"]
        exact_section=getattr(self.args,"native",False)
        result["status"]=("mesh_local_radial_fold" if exact_section and native_ok and secant_ok and result["local_barrier_J"]>0
                else "solver_grid_candidate" if not exact_section else "native_stationarity_curvature_or_barrier_unresolved")
        if result["status"]=="mesh_local_radial_fold" and getattr(self.args,"verify_full_connection",False):
            if not high_min or side>=0:
                result["status"]="other_radial_fold_not_large_lobe_loss_on_thickening"
            else:
                result["large_lobe_connection"]=self.verify_full_connection(hp,minimum["C_mm"])
                if not result["large_lobe_connection"]["passed"]:
                    result["status"]="local_pair_full_amplitude_connection_unresolved"
        result["scope"]="local radial pair; arrival at C=0 requires an independently continued downhill path"
        return result


def refine(args,cfg):
    if getattr(args,"native_jacobian",False) and not getattr(args,"native",False):
        raise ValueError("native-jacobian requires original-span corrected sections")
    cat=catalog(args.receipts,cfg)
    if abs(np.remainder(args.alpha+90.,180.)-90.)<1e-10:
        return dict(status="natural_A_has_no_finite_collapse_thickness",alpha_deg=args.alpha,size=args.size)
    lo,hi=args.h_bracket
    cl,ch=args.C_bracket
    if not 0<lo<hi or not 0<=cl<ch:
        raise ValueError("require positive ordered thicknesses and ordered nonnegative physical amplitudes in mm")
    if len(args.mesh)==5:
        args.mesh=tuple(args.mesh)+(0,)
    eligible=[p for p in cat["profiles"] if abs(p["alpha_deg"]-args.alpha)<1e-10 and p["size"]==args.size and
              tuple(p["mesh"])==args.mesh and p["direction"]==args.direction]
    frames=sorted({p["frame"] for p in eligible})
    chosen=getattr(args,"frame",None) or ("polar_caps" if "polar_caps" in frames else "area_eckart")
    eligible=[p for p in eligible if p["frame"]==chosen]
    windows=[w for w in cat["possible_radial_fold_windows"] if w["frame"]==chosen and
             abs(w["alpha_deg"]-args.alpha)<1e-10 and w["size"]==args.size and
             tuple(w["mesh"])==args.mesh and w["direction"]==args.direction and
             w["h_interval_mm"][0]<=lo and w["h_interval_mm"][1]>=hi and
             w["C_interval_mm"][0]<ch and w["C_interval_mm"][1]>cl]
    base=dict(alpha_deg=args.alpha,size=args.size,mesh=list(args.mesh),direction=args.direction,frame=chosen,
              requested_C_bracket_mm=args.C_bracket,requested_h_bracket_mm=args.h_bracket,
              parameters_sha256=digest(args.parameters),corrector_sha256=digest(Path(__file__)))
    ext=getattr(args,"external_candidate",None)
    parent=getattr(args,"recovery_parent",None)
    if parent is not None:
        c,h=args.restart_ch
        if len(eligible)!=1 or not cl<c<ch or not lo<h<hi or not getattr(args,"pinned_restart",False):
            raise ValueError("positive recovery window requires the actual pinned parent field in its interior")
        profile=eligible[0]
        windows=[dict(kind="saved_native_parent",parent_state_sha256=parent["state_sha256"],seed_C_mm=c,
                      seed_h_mm=h,C_interval_mm=[cl,ch],h_interval_mm=[lo,hi],receipt=profile["receipt"],
                      frame=chosen,scope="local search from the archived original-span conditional equilibrium")]
    if not windows and ext is not None and eligible:
        other=json.loads(ext.read_text())
        if (other.get("schema")!="q151-local-radial-fold-v1" or not other.get("bracket_verified")
                or not other.get("source_revision") or not other.get("script_sha256") or not other.get("input_sha256")
                or other.get("scale_case")!=args.size or abs(other.get("angle_deg",-1)-args.alpha)>1e-10):
            return dict(base,status="external_seed_identity_or_physical_controls_do_not_match")
        eh=float(other["fold"]["h_mm"])
        profile=min(eligible,key=lambda p:abs(p["h_mm"]-eh))
        ec=float(other["fold"]["C_over_C0"])*max(r["C_mm"] for r in profile["samples"])
        if lo<=eh<=hi and cl<=ec<=ch:
            windows.append(dict(kind="external_Ritz_seed_only",source=other["source_revision"],
                run_id=other.get("run_id"),external_file=str(ext),external_sha256=digest(ext),
                external_frame="whole-shell revolution-area template",external_sensor="two near-equator Gauss rings",
                seed_h_mm=eh,seed_C_mm=ec,external_C_over_C0=other["fold"]["C_over_C0"],
                C_interval_mm=[cl,ch],h_interval_mm=[lo,hi],receipt=profile["receipt"],
                frame=chosen,scope="numeric initial guess only; solve and accept on own frame, equator, and mesh"))
    if not windows:
        return dict(base,status="no_sampled_pair_count_change_in_supplied_receipts",
                    claim="no numerical critical thickness inferred")
    window=min(windows,key=lambda w:abs(np.mean(w["C_interval_mm"])-.5*(cl+ch)))
    profile=next(p for p in cat["profiles"] if p["receipt"]==window["receipt"])
    corrector=None
    try:
        corrector=Corrector(args,cfg,window,profile)
        result=corrector.fold()
    except (BranchFailure,ArithmeticError,RuntimeError,np.linalg.LinAlgError) as exc:
        result=dict(status="continuation_unresolved",reason=str(exc))
    if corrector is not None:
        base.update(provenance=corrector.prov,conditioned_evaluations=corrector.records)
        if getattr(args,"native_jacobian",False):
            base["outer_jacobians"]=[audit for _,audit in corrector.jacobians.values()]
    return dict(base,candidate_window=window,level=profile["level"],level_order=profile["level_order"],
                native_quadrature=profile.get("native_quadrature"),**result)


def compare(a,b,cfg):
    out=dict(coarse_status=a["status"],fine_status=b["status"],pass_gate=False)
    if a.get("frame","area_eckart")!=b.get("frame","area_eckart"):
        return dict(out,reason="body-frame and azimuth observable mismatch")
    if a.get("provenance",{}).get("control_signature")!=b.get("provenance",{}).get("control_signature"):
        return dict(out,reason="collective gauge or harmonic observation quadrature mismatch")
    if a.get("native_quadrature")!=b.get("native_quadrature"):
        return dict(out,reason="physical output integration rules differ")
    identity=("size","alpha_deg","direction","larger_C_root_is_minimum","pair_disappears_as_h_increases")
    if a["status"]!="mesh_local_radial_fold" or b["status"]!="mesh_local_radial_fold":
        return dict(out,reason="both levels need independently verified local folds")
    if any(a[k]!=b[k] for k in identity) or a["mesh"]==b["mesh"]:
        return dict(out,reason="event identity or distinct mesh condition failed")
    if a.get("level_order") is None or b.get("level_order")!=a["level_order"]+1:
        return dict(out,reason="adjacent numbered space levels unverified")
    ac,bc=a["mesh"],b["mesh"]
    if len(ac)>5 and len(bc)>5 and ac[5]!=bc[5] and (not ac[5] or bc[5]<ac[5]):
        return dict(out,reason="enrichment families do not form an ordered refinement")
    if not (bc[0]>=ac[0] and bc[1]>=ac[1] and bc[2]>=ac[2] and bc[4]>=ac[4] and
            (ac[3]==0 or 0<bc[3]<=ac[3])):
        return dict(out,reason="fine space or integration rule is not an ordered refinement")
    # Barriers are sampled at level-dependent nearby thicknesses. Comparing
    # those barrier heights as if their controls agreed would be invalid.
    keys=("C_mm","h_mm","dk_dC_N_per_mm2","dforce_dh_N_per_mm")
    delta={k:abs(a[k]-b[k])/max(abs(b[k]),1e-30) for k in keys}
    return dict(out,relative_changes=delta,pass_gate=all(v<=cfg["level_relative_gate"] for v in delta.values()),
                relative_gate=cfg["level_relative_gate"],scope="paired local fold only, numerical adjacent refinement")


def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="command",required=True)
    for op in ("catalog","refine","compare"):
        q=sub.add_parser(op)
        q.add_argument("--out",type=Path,required=True)
        q.add_argument("--parameters",type=Path,default=DEFAULT)
        if op in ("catalog","refine"):
            q.add_argument("--receipts",nargs="+",type=Path,required=True)
        if op=="refine":
            q.add_argument("--frame",choices=("polar_caps","area_eckart"),help="match the recorded body frame")
            q.add_argument("--external-candidate",type=Path,help="verified alternate Ritz fold.json, initialization only")
            q.add_argument("--native-jacobian",action="store_true",help="compute the outer Jacobian from the exact tangent and one original-span directional pass")
            q.add_argument("--native",action="store_true",
                help="use original-span corrected sections and consistent original-span Hessian; needed for mesh-level evidence")
            q.add_argument("--cache",type=Path,required=True)
            q.add_argument("--states",type=Path,required=True)
            q.add_argument("--alpha",type=float,required=True)
            q.add_argument("--size",choices=("H150","D150"),required=True)
            q.add_argument("--mesh",type=parse_mesh,required=True)
            q.add_argument("--h-bracket",type=float,nargs=2,required=True)
            q.add_argument("--C-bracket",type=float,nargs=2,required=True)
            q.add_argument("--direction",choices=("from_A","from_B"),default="from_A")
        if op=="compare":
            q.add_argument("--coarse",type=Path,required=True)
            q.add_argument("--fine",type=Path,required=True)
    args=p.parse_args()
    cfg=json.loads(args.parameters.read_text())
    if args.command=="catalog":
        result=catalog(args.receipts,cfg)
    elif args.command=="refine":
        result=refine(args,cfg)
    else:
        result=compare(json.loads(args.coarse.read_text()),json.loads(args.fine.read_text()),cfg)
    dump(args.out,result)


if __name__=="__main__":
    main()
