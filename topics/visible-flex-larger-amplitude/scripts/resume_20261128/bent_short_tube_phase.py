"""Public full-domain R776 short-shell physical fit, with three separately continued same-metric chains."""
from pathlib import Path as _material_path_v2
import importlib.util as _material_loader_v2
_material_spec_v2 = _material_loader_v2.spec_from_file_location("_resume_20261128_material_formulas", _material_path_v2(__file__).with_name("shared_material_formulas.py"))
_material_formulas_v2 = _material_loader_v2.module_from_spec(_material_spec_v2)
_material_spec_v2.loader.exec_module(_material_formulas_v2)
import argparse,hashlib,importlib.util,json,os,sys,time
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"resume_20261126"))
import bent_short_tube_fields as fld
import bent_short_tube_system as sysfit
import r778_normal_periodic_closed_corrugation as ref
from scipy.spatial import cKDTree

def put(path,obj):
    return _material_formulas_v2.put(Path, hashlib, json, os, path, obj)

def ah(a):return hashlib.sha256(np.ascontiguousarray(a,dtype="<f8").tobytes()).hexdigest()

def log(d):print(json.dumps(d,sort_keys=True,separators=(",",":"),allow_nan=False),flush=True)

def charts(conf,order,ind,d):
    grid=fld.grid(conf["ns"],conf["nv"],order,ind);ns=fld.names(conf["level"])
    out=[]
    for key,u,v in grid:
        z=fld.target(key,u,v,order);B=fld.basis(key,u,v,z,ns,d,20)
        zh,Bh,C=sysfit.fixed(z,B);out.append((key,u,v,z,zh,Bh,C))
    return out

def base_fields(table,d,ts,order):
    return _material_formulas_v2.base_fields(fld, np, sysfit, table, d, ts, order)

def transfer(old,nodes,ns):
    return _material_formulas_v2.transfer(np, sysfit, old, nodes, ns)

def stage_fit(conf,par,d,old,progress):
    return _material_formulas_v2.stage_fit(base_fields, charts, fld, np, sysfit, transfer, conf, par, d, old, progress)

def true_eval(conf,d,Z,nodes,ns):
    return _material_formulas_v2.true_eval(cKDTree, charts, fld, np, sysfit, conf, d, Z, nodes, ns)

def identity(d,ns,Z,nodes,files,par,path):
    docs={"schema":"r776-inward-normal-swing-closed-field-v1","design":d,"column_names":ns,"actual_coefficient_le_f64":ah(Z),
          "actual_coefficient_shape":list(Z.shape),"time_nodes_le_f64":ah(nodes),"fixed_sources":files,
          "fixed_metric":par["fixed_metric"],"world_motion":"R776 actual left extremal plane minus .008sin(t) with positive material factor, entire right head fixed, design-specific left pose",
          "temporal_basis":"CubicSpline natural left, zero right derivative at pi/2; zero coefficient at t0",
          "continuum_integrals":"R776 frozen initial physical integrals; true short, R776/R778 or broad normal-swing reference fixed in design; shape companion columns at order 20; inherited initial-world columns use the working quadrature; the canonical final field is evaluated at order 20",
          "physical_order":par["defining_order"]}
    raw=json.dumps(docs,sort_keys=True,separators=(",",":")).encode()
    with path.open("wb") as h:np.savez_compressed(h,coefficients=Z,time_nodes=nodes)
    return hashlib.sha256(raw).hexdigest(),docs,dict(path=path.name,bytes=path.stat().st_size,sha256=hashlib.sha256(path.read_bytes()).hexdigest())

def run():
    p=argparse.ArgumentParser()
    for a in ("params","geometry-source","export-source","out"):p.add_argument("--"+a,required=True)
    a=p.parse_args();out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
    par=json.loads(Path(a.params).read_text())
    if Path(a.geometry_source).resolve()!=Path(ref.__file__).resolve():raise ValueError("wrong actual R778 geometry module")
    ep=Path(a.export_source);spec=importlib.util.spec_from_file_location("r772_mesh_terminal",ep)
    ex=importlib.util.module_from_spec(spec);spec.loader.exec_module(ex)
    files={"params":hashlib.sha256(Path(a.params).read_bytes()).hexdigest()}
    for p in [Path(__file__),Path(fld.__file__),Path(sysfit.__file__),Path(ref.__file__),Path(ref.a.__file__),Path(ref.g.__file__),Path(ref.g.guard.__file__),Path(ref.g.guard.old.__file__),
              Path(fld.swing.__file__),Path(fld.rich.__file__),Path(sys.modules["bent_spatial_ring_fields"].__file__),Path(sys.modules["r775_nonplanar_compensated_section_two_jets"].__file__),Path(sysfit.ref.__file__),Path(sys.modules["r767_preloaded_cap_atlas"].__file__),Path(sys.modules["r742_tilted_disk_two_jets"].__file__),ep,
              ep.with_name("closed_body_mesh_terminal.py"),ep.with_name("closed_body_mesh_geometry.py")]:
        files[p.name]=hashlib.sha256(p.read_bytes()).hexdigest()
    assert par["defining_order"]==par["refine"][-1]["check_order"]
    report={"schema":"r776-short-tube-three-closed-fields-run-v1","sources":files,"fixed_metric":par["fixed_metric"],
            "stages":[],"closed_exports":{},"field_families":par["families"],"notes":par["limits"]}
    put(out/"summary.json",report);allstates={};idx=0
    def save_stage(d,conf,old,desc):
        nonlocal idx
        n=idx;idx+=1;start=time.monotonic();log({"stage":n,"start":desc,"budget":conf})
        Z,nodes,ns,hist=stage_fit(conf,par["solver"],d,old,lambda rec:log({"stage":n,**rec}))
        baseline=None
        if old is None:
            raw=true_eval(conf,d,np.zeros_like(Z),nodes,ns)
            baseline={k:raw[k] for k in ("peaks","charts","finite_two_directed_held","phase_axis_floor_minimum_margin")}
        val=true_eval(conf,d,Z,nodes,ns);sha,doc,npz=identity(d,ns,Z,nodes,files,par,out/("stage-%02d-field.npz"%n))
        score=val["peaks"]["gram"]["value"]+.02*max(0.,val["peaks"]["curvature"]["value"]-par["solver"]["curvature_bound"])+.20*max(0.,par["solver"]["area_floor"]-val["peaks"]["area"]["value"])
        st=dict(stage=n,name=desc,design=d,budget=conf,point_sha256=sha,point_identity=doc,field_npz=npz,score=score,
                bare_coarse_candidate=baseline,working_integration_order=conf["order"],training_history=hist,independent=val,
                elapsed_seconds=time.monotonic()-start)
        ret=put(out/("stage-%02d-return.json"%n),st)
        report["stages"].append(dict(stage=n,name=desc,point_sha256=sha,score=score,
               gram=val["peaks"]["gram"],curvature=val["peaks"]["curvature"],area=val["peaks"]["area"],
               complete_stage_file=ret,field_shape=list(Z.shape),field_le_f64_sha256=ah(Z)))
        put(out/"summary.json",report);log({"phase":"stage_complete","stage":n,"point":sha,"score":score,
               "gram":val["peaks"]["gram"],"curvature":val["peaks"]["curvature"]})
        return score,(Z,nodes,ns),sha
    # All three independent design families receive their own complete same-target refinements and final geometry.
    for family,starts in par["families"].items():
        best=None
        for label,d in starts:
            score,state,sha=save_stage(d,par["coarse"],None,family+"-"+label)
            if best is None or score<best[0]:best=(score,state,sha,label,d)
        allstates[family]=best
    for j,conf in enumerate(par["refine"]):
        for family,old in list(allstates.items()):
            _,state,_,label,d=old
            score,new,sha=save_stage(d,conf,state,family+"-"+label+"-refinement-"+str(j+1))
            allstates[family]=(score,new,sha,label,d)
    for family,(_,state,sha,label,d) in allstates.items():
        Z,nodes,ns=state;O=par["defining_order"]
        def f(chart,u,v,t):
            coeff=np.tensordot(sysfit.clock(nodes,[t])[0],Z,axes=1)
            return fld.image(chart,np.asarray(u),np.asarray(v),t,d,O,ns,coeff)
        def target(chart,u,v):return fld.target(chart,np.asarray(u),np.asarray(v),O)
        dest=out if family=="hard_heads" else out/("physical-free" if family=="free_left" else "normal-arc");dest.mkdir(exist_ok=True)
        result=ex.export_final(dest,sha,np.linspace(0.,np.pi/2,65),ref.P,ref.HALF_WIDTH,ref.L,f,
                 target_evaluator=target,mesh_times=np.linspace(0.,np.pi/2,7),cap_atlas=ref.g,material_order=O,
                 profile_extra=fld.profile_breaks(d),end_extra=[0.,ref.g.SM,ref.L-ref.g.SM,ref.L],central_extra=np.unique(np.r_[ref.axial_marks(),-.375,-.25,-.125,0.,.125,.25,.375]),
                 progress=lambda rec:log({"phase":"closed_mesh","family":family,"measurement":rec}))
        doc=put(dest/"closed-geometry-index.json",result)
        report["closed_exports"][family]={"point_sha256":sha,"directory":str(dest.relative_to(out)),
               "index":doc,"finite_extrema":result["finite_extrema"],"complete_requested_meshes":result["complete_requested_meshes"],
               "all_phase_measurements_returned":result["all_phase_measurements_returned"],"errors":result["errors"]}
        put(out/"summary.json",report)
    report["complete"]=True;put(out/"summary.json",report);log({"phase":"terminal","stages":idx})

if __name__=="__main__":run()
