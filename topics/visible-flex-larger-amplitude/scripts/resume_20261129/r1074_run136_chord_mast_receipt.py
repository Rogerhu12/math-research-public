"""Read the actual Run136 records. All complete Cartesian/mesh bytes stay in their runner."""
import hashlib
import json
from pathlib import Path


def fields(obj,names):
    return {k:obj[k] for k in names if isinstance(obj,dict) and k in obj}


def item(path,root):
    h=hashlib.sha256();n=0
    with path.open("rb") as f:
        for block in iter(lambda:f.read(1<<17),b""):
            n+=len(block);h.update(block)
    return dict(path=path.relative_to(root).as_posix(),bytes=n,sha256=h.hexdigest())


def parsed(path):
    try:return json.loads(path.read_text())
    except (OSError,UnicodeError,ValueError) as err:return dict(read_error=str(err))


def small_errors(errors):
    return [fields(a,("where","type","message","phase","fields","errors")) for a in errors]


def evaluated(data):
    if not isinstance(data,dict):return data
    z=fields(data,("requested_phases","completed_full_phase_forms","resolution","donor_mass",
                    "donor_minimum_positive_density","true_inner_frame_tilt"))
    if "errors" in data:z["errors"]=small_errors(data["errors"])
    phases=data.get("phases",[])
    z["phase_errors"]=[dict(phase=x.get("phase"),errors=small_errors(x["errors"])) for x in phases if x.get("errors")]
    z["physical_extrema"]={}
    minimum={"area_ratio_minimum","least_increasing_slope","minimum_native_speed",
             "minimum_template_length_margin","minimum_usable_chord_margin","minimum_reference_bow_energy",
             "minimum_length_root","minimum_original_projection","least_real_endpoint_projection","min_chord"}
    for key,val in data.get("extremes",{}).items():
        if not isinstance(val,dict):
            z["physical_extrema"][key]=val;continue
        direction="minimum" if key in minimum else "maximum"
        v=fields(val,(direction,direction+"_phase"))
        phase=v.get(direction+"_phase")
        row=next((x for x in phases if x.get("phase")==phase),{})
        if key.startswith("active_"):
            v["address"]=row.get("active_rows",{}).get(key)
        elif key=="inverse_normal_chord":
            v.update(fields(row,("ordered_addresses","coincident_pairs")))
        elif key in ("own_initial_relative_gram","original_initial_relative_gram","principal_absmax","area_ratio_minimum"):
            v["address"]=row.get("forms",{}).get(key)
        z["physical_extrema"][key]=v
    if phases:
        z["fixed_initial_and_crown"]=phases[0].get("geometry_scope")
        z["last_measured_two_rims"]=phases[-1].get("joins")
    return z


def stage(path,root):
    a=parsed(path)
    b=fields(a,("family","stage","id","level","seed","parent","status","requested_phases","score",
                "target","original_target","field","optimization_returned","vs_original","vs_preceding_refit",
                "vs_frozen_original_representation","read_error"))
    if "errors" in a:b["errors"]=small_errors(a["errors"])
    if "measurements" in a:b["measurements"]=evaluated(a["measurements"])
    if "history" in a:
        h=a["history"]
        if not isinstance(h,dict):b["solver"]=h
        else:
            hs=h.get("history",[])
            b["solver"]=fields(h,("actual_evaluations","nit","status","message","all_requested_phases"))
            rejected=h.get("rejected_physical_trials",[])
            b["solver"]["rejected_trial_evaluations"]=len(rejected)
            b["solver"]["last_rejected_physical_trial"]=rejected[-1] if rejected else None
            b["solver"]["admissible_trial_evaluations"]=len(hs)
            b["solver"]["last_admissible_evaluation"]=None if not hs else hs[-1]
            b["solver"]["minimum_objective"]=min((v["objective"] for v in hs),default=None)
    return dict(identity=item(path,root),record=b)


def summarize(out,family=None,terminal=False):
    root=Path(out);last=root/"family-return.json";folder=root/"terminal"/"closed-body-mesh"
    r=dict(schema="run136-two-rigid-sleeve-chord-mast-receipt-v1",family=family,
           stage=[],frozen=[],refit=[],terminal=None)
    for k,pattern in (("stage","stage-*-return.json"),("frozen","frozen-level-*-return.json"),
                      ("refit","fixed-metric-refit-*-return.json")):
        for p in sorted(root.glob(pattern)):
            v=stage(p,root);r[k].append(v)
            if r["family"] is None:r["family"]=v["record"].get("family")
    if (root/"original-metric.json").is_file():
        p=root/"original-metric.json";r["frozen_target"]=dict(identity=item(p,root),record=parsed(p))
    if last.is_file():
        a=parsed(last)
        r["family_end"]=dict(identity=item(last,root),record=fields(a,("schema","family","terminal_choice",
             "original_target","terminal_field","terminal_errors","requested_phases","requested_meshes","read_error")))
    idx=folder/"closed-geometry-index.json"
    if idx.is_file():
        a=parsed(idx)
        r["terminal"]=dict(identity=item(idx,root),**fields(a,("point_sha256","completed_phases",
            "initial_mesh_D","requested_phases","requested_meshes","extrema","meshes","detail_files",
            "errors","initial_diagnostic_errors","nonfinite_index_fields","topology","read_error")))
    elif folder.is_dir():
        details=sorted(folder.glob("phase-*-geometry.json"))
        meshfiles=sorted(folder.glob("phase-*.ply.gz"))
        q=dict(index_returned=False,geometry_reports=len(details),meshes=[item(p,root) for p in meshfiles])
        if terminal:
            q["detail_files"]=[dict(phase=parsed(p).get("phase"),**item(p,root)) for p in details]
            q["phase_errors"]=[dict(phase=a.get("phase"),errors=a.get("errors")) for a in map(parsed,details)
                               if a.get("errors") or a.get("read_error")]
        if details:
            p=details[-1];q["latest"]=dict(identity=item(p,root),record=fields(parsed(p),("phase","whole_metrics","errors")))
        r["terminal"]=q
    return r
