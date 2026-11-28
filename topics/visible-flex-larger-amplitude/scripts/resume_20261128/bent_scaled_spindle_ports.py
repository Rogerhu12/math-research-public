"""Run 62. Whole fixed R796 material, two joined world mouths and a scaled R800 transfer."""
import argparse
import hashlib
import importlib.util
import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"resume_20261126"))
import bent_spindle_cap_flare_phase as fit
import bent_scaled_spindle_ports_fields as field
import r800_scaled_complete_left_transfer as ode
import r796_spindle_cap_complete_lever as g

# Reuse the full run59 normal equations, line searches, station moments and
# independent evaluation. Their tables must come from this physical map.
fit.fld = field


def file_id(path):
    path = Path(path)
    digest = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda:f.read(1<<20),b""):
            digest.update(block)
    return dict(name=path.name,bytes=path.stat().st_size,sha256=digest.hexdigest())


def point_id(par,d,keys,nodes,Z,files,dest):
    record = dict(schema="run62-scaled-spindle-two-world-ports-v1",design=d,
        target=par["fixed_metric"],sources=files,columns=keys,
        coefficients_shape=list(Z.shape),coefficient_le_f64=fit.ah(Z),
        times_le_f64=fit.ah(nodes),temporal_basis="retained run59 anchored cubic splines",
        position="two world end traces, entire scaled R800 position and free physical R796 corrections")
    word = json.dumps(record,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
    with dest.open("wb") as h:
        np.savez_compressed(h,coefficients=Z,time_nodes=nodes)
    return hashlib.sha256(word).hexdigest(),record,file_id(dest)


def gram_operator(base,delta,epsilon):
    # Orthogonal base meridian charts. Evaluate (G-G0)/epsilon directly.
    U,V = base[:,1],base[:,2]
    p,q = delta[:,1],delta[:,2]
    def dot(a,b):return np.einsum("ij,ij->i",a,b)
    eu,ev = dot(U,U),dot(V,V)
    a = (2*dot(U,p)+epsilon*dot(p,p))/eu
    b = (dot(U,q)+dot(V,p)+epsilon*dot(p,q))/np.sqrt(eu*ev)
    c = (2*dot(V,q)+epsilon*dot(q,q))/ev
    return .5*(np.abs(a+c)+np.hypot(a-c,2*b))


def port_report(conf,d,state,stage,out):
    Z,nodes,keys = state
    angles = g.P*np.arange(conf["check_ns"])/conf["check_ns"]
    times = np.unique(np.r_[np.linspace(0.,np.pi/2,conf["check_phases"]),.15,.35,np.pi/4,np.pi/3])
    order = conf["check_order"]
    y = np.unique(np.r_[np.linspace(0,ode.STOP,conf["check_nv"]+1),0.,g.SM/2,g.SM,
                 ode.LENGTH-g.SM,ode.LENGTH-g.SM/2,ode.LENGTH,ode.LENGTH+.30,ode.STOP])
    samples = []
    for chart,knots in (("end-",ode.LENGTH-y[y<=ode.LENGTH]),
                        ("cylinder",y[y>=ode.LENGTH]-ode.LENGTH+g.LEFT-g.SHIFT),
                        ("cap-",np.linspace(.025,1.,conf["check_nv"]+1))):
        e,v = (a.ravel() for a in np.meshgrid(angles,knots,indexing="ij"))
        samples.append((chart,e,v,field.target(chart,e,v,order)))
    rows,port_arrays = [],[]
    eps = d["epsilon"]
    for t,coeff in zip(times,np.einsum("ti,ikd->tkd",fit.sysfit.clock(nodes,times),Z)):
        t = float(t)
        tb = field.table(t,d,order)
        amp = float(np.sin(t)**2)
        per = dict(phase=t,epsilon_hex=eps.hex(),lambda_minus_1_hex=(eps*amp).hex(),
              rounded_lambda_hex=(1+eps*amp).hex(),min_abs_L=tb.min_abs_l,
              accepted_ode_steps=tb.steps,rhs_calls=tb.nfev,
              scaled_frame_Ftheta_defect=tb.frame_gradient_defect,
              scaled_solved_state_absmax=tb.scaled_max.tolist(),left_comparisons={})
        _,M = field.pose(-1,t,order)
        for chart,e,v,F0 in samples:
            rigid = field.move_jet(F0,-1,t,order)
            delta = field.scaled_left(chart,e,v,t,d,order)@M
            actual = rigid+eps*delta
            rounded = (actual-rigid)/eps
            wanted = gram_operator(rigid,delta,eps)
            rounded_gram = gram_operator(rigid,rounded,eps)
            per["left_comparisons"][chart] = dict(
                scaled_base_gram_operator_max=float(wanted.max()),
                float64_world_subtraction_gram_over_eps_max=float(rounded_gram.max()),
                scaled_position_max=float(np.linalg.norm(delta[:,0],axis=-1).max()),
                float64_subtraction_minus_scaled_sixjet_max=np.max(np.abs(rounded-delta),axis=(0,2)).tolist())
        pair = []
        per["world_port_sixjet_jump"] = {}
        for side,s in ((-1,0.),(1,g.old.BEND)):
            v = np.full_like(angles,s-g.SHIFT)
            F0 = field.target("cylinder",angles,v,order)
            native = field.image("cylinder",angles,v,t,d,order,keys,coeff)
            waist = field.center(angles,v+g.SHIFT,t,d,order)
            B = field.basis("cylinder",angles,v,field.target("cylinder",angles,v,20),keys,d,20)
            fitted = field.apply(waist,B,coeff,0.,False)[0] if t else waist
            per["world_port_sixjet_jump"][str(side)] = np.max(np.abs(native-fitted),axis=(0,2)).tolist()
            pair.append(np.stack((native,fitted,F0)))
        port_arrays.append(np.stack(pair))
        rows.append(per)
    path = out/("stage-%02d-bilateral-world-jets.npz"%stage)
    with path.open("wb") as fp:
        np.savez_compressed(fp,material_e=angles,phase=times,
                            fitted_left_right_and_center_and_initial=np.asarray(port_arrays))
    return dict(scaled_phase_comparisons=rows,fitted_bilateral_world_jet_arrays=file_id(path),
           array_axes=["phase","left/right","head-side/waist-side/reference","material e","six-jet","XYZ"],
           comparison_scope="Scaled metrics and frame discrepancies apply only to the bare left chart at these finite nodes. The physical fit and terminal meshes are evaluated independently. World-space differences use actual binary64 arithmetic.")


def main():
    p = argparse.ArgumentParser()
    for name in ("params","geometry-source","export-source","out"):
        p.add_argument("--"+name,required=True)
    args = p.parse_args()
    par = json.loads(Path(args.params).read_text())
    if Path(args.geometry_source).resolve()!=Path(g.__file__).resolve():
        raise ValueError("The selected source does not define R796.")
    out = Path(args.out)
    out.mkdir(parents=True,exist_ok=True)
    spec = importlib.util.spec_from_file_location("run62_mesh",args.export_source)
    ex = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ex)
    folders = {Path(__file__).resolve().parent,Path(g.__file__).resolve().parent}
    paths = {Path(__file__).resolve(),Path(args.params).resolve(),Path(args.export_source).resolve()}
    for module in tuple(sys.modules.values()):
        candidate = getattr(module,"__file__",None)
        if candidate:
            f = Path(candidate).resolve()
            if f.suffix==".py" and f.parent in folders:
                paths.add(f)
    files = {p.name:file_id(p) for p in sorted(paths)}
    report = dict(schema="run62-two-world-ports-full-R796-v1",stages=[],closed_exports={},
                  source_files=files,fixed_metric=par["fixed_metric"],families=par["families"],
                  limits=par["limits"],status="scientific entry",complete=False)
    fit.put(out/"summary.json",report)
    def stage(family,label,design,conf,old,level):
        d = field.configure(design,conf)
        n = len(report["stages"])
        start = time.monotonic()
        fit.log(dict(stage=n,family=family,start=label,level=level,budget=conf))
        Z,nodes,keys,hist = fit.stage_fit(conf,par["solver"],d,old,
            lambda row:fit.log(dict(stage=n,**row)))
        state = Z,nodes,keys
        bare = None
        if old is None:
            bare = fit.true_eval(conf,d,np.zeros_like(Z),nodes,keys,par["solver"])
        val = fit.true_eval(conf,d,Z,nodes,keys,par["solver"])
        idn,words,state_file = point_id(par,d,keys,nodes,Z,files,out/("stage-%02d-field.npz"%n))
        natural = port_report(conf,d,state,n,out)
        natural.update(point_sha256=idn,stage=n,physical_ports=val.pop("physical_ports"),
            each_complete_flare=val.pop("each_complete_flare"),
            full_station_harmonic_peaks=val.pop("full_station_harmonic_peaks"),
            retained_port_columns=fit.PORT_COLUMNS,
            inherited_bare_rim_formula="Historical run59 bare_rim_y_difference and rounded lambda use binary64 subtraction. Scaled cap and separate ordinary six-jet comparisons above are authoritative for small changes.")
        returns = fit.put(out/("stage-%02d-transfer.json"%n),natural)
        gram = val["peaks"]["gram"]["value"]
        curvature = val["peaks"]["curvature"]["value"]
        area = val["peaks"]["area"]["value"]
        score = gram+.02*max(0.,curvature-par["solver"]["curvature_bound"])+.20*max(0.,par["solver"]["area_floor"]-area)
        st = dict(stage=n,family=family,label=label,level=level,design=d,budget=conf,
              point_sha256=idn,point_identity=words,state_file=state_file,training_history=hist,
              independent=val,bare_coarse_candidate=bare,complete_transfer_report=returns,
              score=score,elapsed_seconds=time.monotonic()-start)
        ret = fit.put(out/("stage-%02d-return.json"%n),st)
        report["stages"].append(dict(stage=n,family=family,label=label,level=level,
              point_sha256=idn,score=score,gram=gram,curvature=curvature,area=area,
              complete_return=ret,complete_transfer=returns,runner_field=state_file))
        report["status"]="returned stage "+str(n)
        fit.put(out/"summary.json",report)
        fit.log(dict(stage=n,phase="returned",point=idn,gram=gram,curvature=curvature,area=area))
        return score,state,idn,label,design
    winners = {}
    for family,starts in par["families"].items():
        best = None
        for label,design in starts:
            actual = stage(family,label,design,par["coarse"],None,0)
            if best is None or actual[0]<best[0]:
                best = actual
        winners[family] = best
    for level,conf in enumerate(par["refine"],1):
        for family,previous in list(winners.items()):
            _,old,_,label,design = previous
            winners[family] = stage(family,label,design,conf,old,level)
    O = par["defining_order"]
    for family,(_,state,idn,label,design) in winners.items():
        Z,nodes,keys = state
        d = field.configure(design,par["refine"][-1])
        def position(chart,u,v,t):
            co = np.tensordot(fit.sysfit.clock(nodes,[t])[0],Z,axes=1)
            return field.image(chart,u,v,t,d,O,keys,co)
        dest = out/family
        dest.mkdir(exist_ok=True)
        result = ex.export_final(dest,idn,np.unique(np.r_[np.linspace(0.,np.pi/2,65),.15,.35,np.pi/3]),
            g.P,g.HALF_WIDTH,g.L,position,
            target_evaluator=lambda ch,u,v:field.target(ch,np.asarray(u),np.asarray(v),O),
            mesh_times=np.linspace(0.,np.pi/2,7),cap_atlas=g,material_order=O,
            profile_extra=np.unique(np.r_[g.profile_marks(),g.P*np.arange(48)/48]),
            end_extra=[0.,g.SM/2,g.SM,g.old.L/2,g.old.L-g.SM,g.old.L-g.SM/2,g.old.L,g.old.L+g.COLLAR/2,g.L],
            central_extra=np.unique(np.r_[g.axial_marks(),g.old.BEND*np.arange(25)/24-g.SHIFT]),
            progress=lambda row:fit.log(dict(phase="closed_mesh",family=family,measurement=row)))
        index = fit.put(dest/"closed-geometry-index.json",result)
        report["closed_exports"][family] = dict(point_sha256=idn,index=index,
            finite_extrema=result["finite_extrema"],complete_requested_meshes=result["complete_requested_meshes"],
            all_phase_measurements_returned=result["all_phase_measurements_returned"],errors=result["errors"])
        fit.put(out/"summary.json",report)
    report.update(complete=True,status="all requested stages and terminal calls returned")
    fit.put(out/"summary.json",report)
    fit.log(dict(phase="terminal",stages=len(report["stages"]),families=list(winners)))


if __name__=="__main__":
    main()
