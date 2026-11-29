"""One finite receipt per original Run132 family. Hashes identify whole outputs without publishing raw fields."""
import hashlib
import json
from pathlib import Path


def identity(path,root):
    h=hashlib.sha256()
    size=0
    with path.open("rb") as f:
        for part in iter(lambda:f.read(131072),b""):
            h.update(part)
            size+=len(part)
    return dict(path=path.relative_to(root).as_posix(),bytes=size,sha256=h.hexdigest())


def select(d,keys):
    return {k:d[k] for k in keys if isinstance(d,dict) and k in d}


def parse(path):
    try:
        return json.loads(path.read_text())
    except (ValueError,OSError,UnicodeError) as err:
        return dict(read_error=str(err))


def errors(ee):
    return [select(e,("where","type","error","message","phase")) for e in ee]


def level(path,root):
    rec=parse(path)
    brief=select(rec,("family","id","seed","status","field","donor_word","field_sha256","parent_field","score","read_error"))
    if "errors" in rec:
        brief["errors"]=errors(rec["errors"])
    hist=rec.get("history")
    if isinstance(hist,dict):
        summary=select(hist,("fixed_phase_zero","requested_phase_knots","workers","returned_without_errors","accepted_iterations"))
        stages=hist["independent_positive_phase_fits"]
        summary["all_positive_phase_failures"]=[[r["phase"],errors(r["errors"])] for r in stages if r["errors"]]
        complete=[r for r in stages if r.get("last") is not None and r.get("first") is not None]
        if complete:
            for k in ("metric_operator","maximum_abs_principal","max_tested_signed_chord"):
                v=max(complete,key=lambda e:e["last"][k])
                summary["worst_"+k]=dict(phase=v["phase"],initial=v["first"][k],final=v["last"][k],
                    material=v["last"]["material"] if k=="metric_operator" else None,
                    ordered=v["last"]["worst_tested_ordered"] if k=="max_tested_signed_chord" else None)
        brief["solve"]=summary
    rr=rec.get("measurements")
    if isinstance(rr,dict):
        brief["measurements"]={}
        for label,m in rr.items():
            d=dict(requested=m["requested"],errors=errors(m.get("errors",[])))
            f=m.get("forms");w=m.get("world")
            if f:
                d.update(select(f,("returned","radial","angular","worst_gram","largest_six_jet_change")))
                if f.get("worst_curvature"):
                    d["worst_curvature"]=select(f["worst_curvature"],("phase","max_abs_principal"))
                d["phase_form_failures"]=errors(f.get("errors",[]))
            if w:
                d.update(select(w,("completed_phases","initial_mesh_D","index_file")))
                d["world_failures"]=errors(w.get("errors",[]))
                ex=w.get("extrema",{})
                for k in ("principal_absmax","inverse_normal_chord","sixjet_jump","static_orbit_baseline_gram",
                          "maximum_cartesian_phase_displacement_from_static_orbit","tetrahedron_any_plane_lower",
                          "held_over_initial_D","grip_over_initial_D","finite_PL_euclidean_lower"):
                    if k in ex:
                        d[k]=[ex[k]["maximum"],ex[k]["maximum_phase"]]
            brief["measurements"][label]=d
    return dict(identity=identity(path,root),record=brief)


def summarize(out,family=None,terminal=False):
    root=Path(out)
    report=dict(schema="run132-fixed-initial-dynamic-sphere-receipt-v1",family=family,stage=[],frozen=[],refit=[])
    for k,pattern in (("stage","stage-*-return.json"),("frozen","frozen-level-*-return.json"),("refit","fixed-metric-refit-*-return.json")):
        report[k]=[level(p,root) for p in sorted(root.glob(pattern))]
    for key,filename in (("fixed_target","fixed-donor.json"),("family_end","family-return.json")):
        p=root/filename
        if p.is_file():
            d=parse(p)
            if key=="family_end":
                d=select(d,("schema","family","terminal_field","terminal_errors","frozen_field_sha256","requested_phases",
                            "requested_meshes","returned_phases","returned_meshes","initial_material_routes","read_error"))
            report[key]=dict(identity=identity(p,root),record=d)
    donor=root/"reconstructed-normal-budget"
    if donor.is_dir():
        ds=sorted(donor.glob("stage-*-return.json"))
        df=sorted(donor.glob("fixed-*-return.json"))
        report["original_run125_program_reconstruction"]=dict(stage_returns=[identity(p,root) for p in ds],
                                                             fixed_returns=[identity(p,root) for p in df])
        if (donor/"family-summary.json").is_file():
            p=donor/"family-summary.json";a=parse(p);t=a.get("terminal") or {}
            report["original_run125_program_reconstruction"].update(family_end=identity(p,root),field=a.get("terminal_field"),
                             actual_terminal_phases=t.get("completed_phases"),mesh_count=len(t.get("meshes",[])))
    path=root/"fixed-initial-material-routes.json"
    if path.is_file():
        d=parse(path);v=d.get("result")
        report["two_rim_routes"]=dict(identity=identity(path,root),errors=errors(d.get("errors",[])),
            observation=select(v,("grid","lower_order_grid","full_comparison_count","max_route_quadrature_difference",
                                  "maximum_observed_necessary_gram","scope")))
    folder=root/"terminal"/"closed-body-mesh"
    path=folder/"closed-geometry-index.json"
    if path.is_file():
        d=parse(path)
        report["terminal"]=dict(identity=identity(path,root),**select(d,("point_sha256","completed_phases","initial_mesh_D","requests",
                                  "extrema","meshes","errors","topology","macro","read_error")))
        ex=d.get("extrema",{}).get("actual_initial_gram")
        if ex:
            row=next((x for x in d.get("phases",[]) if x["phase"]==ex["maximum_phase"]),{})
            report["terminal"]["worst_true_gram_witness"]=select(row,("phase","worst_material","three_unit_entries_at_worst"))
        nr=d.get("initial_mesh_D")
        if nr:
            normalized={}
            for key in ("principal_absmax","inverse_normal_chord"):
                ext=d.get("extrema",{}).get(key)
                if ext and ext["maximum"]>0:
                    normalized[key]=dict(minimum_radius_over_own_D=1/(nr*ext["maximum"]),phase=ext["maximum_phase"])
            report["terminal"]["finite_radius_ratios"]=normalized
    elif folder.is_dir():
        d=sorted(folder.glob("phase-*-geometry.json"))
        ms=sorted(folder.glob("phase-*.ply.gz"))
        report["terminal"]=dict(index_returned=False,detail_count=len(d),mesh_file_identities=[identity(x,root) for x in ms])
        if d:
            report["terminal"]["latest"]=dict(identity=identity(d[-1],root),row=select(parse(d[-1]),("phase","whole_metrics","world_error")))
    return report
