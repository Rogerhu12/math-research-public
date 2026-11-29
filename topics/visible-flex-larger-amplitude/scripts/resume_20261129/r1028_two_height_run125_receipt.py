"""Compact summaries of the actual Run125 worker outputs. No scientific path is executed here."""
from pathlib import Path
import collections
import hashlib
import json


def _take(obj,keys):
    return {k:obj[k] for k in keys if isinstance(obj,dict) and k in obj}


def _identity(path,root):
    raw=path.read_bytes()
    return dict(path=path.relative_to(root).as_posix(),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())


def _read(path,root):
    ident=_identity(path,root)
    try:return ident,json.loads(path.read_bytes())
    except (ValueError,UnicodeError) as err:return ident,{"read_error":str(err)}


def _problem(obj):
    return _take(obj,("where","error","message","read_error"))


def _lengths(o):
    if not isinstance(o,dict):return o
    zz=_take(o,("error","message","required_maximum_end_chord","rotational_design_length","rotational_design_minus_required","radial_gauss_nodes","angular_labels"))
    for k in ("initial","original"):
        if k in o:zz[k]=_take(o[k],("minimum","minimizing_psi","minimum_minus_required","necessary_relative_gram_lower_estimate")) if isinstance(o[k],dict) else o[k]
    return zz


def _chart(o):
    if not isinstance(o,dict):return o
    r=_take(o,("error","message","actual_projected_gate_height","actual_projected_gate_radial","stored_gate_all_six_world_jets","gate_error"))
    for side in ("left","right"):
        if side in o:
            a=o[side]
            r[side]=_take(a,("status","minimum_projection_determinant","darboux","turn_period_max","vector_translation_period_max",
                 "developed_position_vs_frozen","developed_radial_vs_frozen"))
    return r


def _static(o):
    if not isinstance(o,dict):return o
    r=_take(o,("phase_count","successful_phases","worst","extrema","radial_count","angular_count"))
    if "charts" in o:r["charts"]=_chart(o["charts"])
    if "all_phase_endpoint_lengths" in o:r["lengths"]=_lengths(o["all_phase_endpoint_lengths"])
    if "errors" in o:r["errors"]=[_problem(e) for e in o["errors"]]
    return r


def _macro(o):
    if not isinstance(o,dict):return o
    return _take(o,("basis_l1_world_correction_upper","initial_z_upper","initial_whole_diameter_upper","held_lower",
               "held_ratio_lower","grip_ratio_lower","whole_E3_strict_if_embedded","theta"))


def _geometry(o,complete=False):
    if not isinstance(o,dict):return o
    r=_take(o,("requests","completed_phases","index_file","initial_mesh_D","grids"))
    if "errors" in o:r["errors"]=[_take(e,("phase","error","message")) for e in o["errors"]]
    if "extrema" in o:
        if complete:r["extrema"]=o["extrema"]
        else:
            r["extrema"]={}
            for k,side in (("actual_initial_gram","maximum"),("fixed_original_F0_gram","maximum"),("principal_absmax","maximum"),
                           ("inverse_normal_chord","maximum"),("sixjet_jump","maximum"),("annulus_area_min","minimum")):
                if k in o["extrema"]:r["extrema"][k]=_take(o["extrema"][k],(side,side+"_phase"))
    if complete:
        for k in ("topology","meshes","point_sha256","caps"):
            if k in o:r[k]=o[k]
        if "macro" in o:r["continuous_macro"]=_macro(o["macro"])
        if "endpoint_lengths" in o:r["endpoint_lengths"]=_lengths(o["endpoint_lengths"])
        if "static_two_height" in o:r["static_two_height"]=_chart(o["static_two_height"])
    return r


def _stage(o):
    if not isinstance(o,dict):return o
    r=_take(o,("id","family","level","parent","seed","status","dictionary","score","field","requested_phases","read_error"))
    if "errors" in o:r["errors"]=[_problem(e) for e in o["errors"]]
    if "train_history" in o:
        hist=o["train_history"]
        r["optimizer_iterations"]=len(hist)
        if hist:r["last_training"]=_take(hist[-1],("maximum_design_entry","true_maximum_principal","height_peaks","required_chord","minimum_F0_meridian","design_meridian","accepted_cost"))
    if "static" in o:r["static"]=_static(o["static"])
    if "world" in o:r["world"]=_geometry(o["world"])
    if "macro" in o:r["macro"]=_macro(o["macro"])
    return r


def _fixed(o):
    if not isinstance(o,dict):return o
    r=_take(o,("id","family","status","fixed_original","field","frozen_radial_metric_sha256","requested_phases","refit_vs_original","refit_vs_previous","read_error"))
    if "caught_errors" in o:r["errors"]=[_problem(e) for e in o["caught_errors"]]
    for k in ("fixed_field_measurements","fixed_metric_refit_measurements"):
        if k in o:r[k]=_static(o[k])
    if "world" in o:r["world"]=_geometry(o["world"])
    if "macro" in o:r["macro"]=_macro(o["macro"])
    return r


def summarize(out,family=None,terminal=False):
    root=Path(out)
    if family is not None and (root/family).is_dir():root=root/family
    res=dict(schema="run125-receipt-v1",stage=[],fixed=[],terminal=None)
    if family is not None:res["family"]=family
    if not root.exists():return res
    for name,suffix,fn in (("stage","stage-[0-9][0-9]-return.json",_stage),("fixed","fixed-[0-9][0-9]-return.json",_fixed)):
        paths=sorted(root.glob(suffix))
        for i,path in enumerate(paths):
            ident,o=_read(path,root);row=fn(o)
            if not terminal and i+1<len(paths):
                row=_take(row,("id","family","level","seed","status","score","errors","field","frozen_radial_metric_sha256"))
            res[name].append(dict(identity=ident,record=row))
    sub=root/"terminal"/"closed-body-mesh"
    index=sub/"closed-geometry-index.json"
    if index.exists():
        ident,o=_read(index,root)
        gm=_geometry(o,True);gm["actual_row_count"]=len(o.get("phases",[]))
        # Each path in the source was relative to the terminal's parent.
        for mesh in gm.get("meshes",[]):
            path=root/"terminal"/mesh["path"]
            if path.is_file():mesh["actual_file"]=_identity(path,root)
        res["terminal"]=dict(identity=ident,record=gm)
    elif sub.exists():
        details=sorted(sub.glob("phase-[0-9][0-9][0-9]-geometry.json"))
        partial={"partial":True,"detail_count":len(details),"meshes":[]}
        if details:
            ident,o=_read(details[-1],root)
            partial["last_detail"]=dict(identity=ident,record=_take(o,("phase","whole_metrics","world_error","mesh_error")))
        for path in sorted(sub.glob("phase-*.ply.gz")):
            partial["meshes"].append(_identity(path,root))
        res["terminal"]=partial
    end=root/"family-summary.json"
    if end.exists():
        ident,o=_read(end,root)
        res["family_end"]=dict(identity=ident,record=_take(o,("family","schema","terminal_field","terminal_errors","requested_phases","requested_meshes",
                "initial_metric_and_original_F0_sha256","read_error")))
    res["stage_status_counts"]=dict(collections.Counter(x["record"].get("status","absent") for x in res["stage"]))
    res["fixed_status_counts"]=dict(collections.Counter(x["record"].get("status","absent") for x in res["fixed"]))
    return res
