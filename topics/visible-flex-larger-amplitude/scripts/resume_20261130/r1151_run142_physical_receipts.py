"""Run 142 public reader. Data stored by the solver remains on its original runner."""
from hashlib import sha256
import json
from pathlib import Path


def info(p):
    h=sha256()
    with p.open("rb") as f:
        for block in iter(lambda:f.read(1<<20),b""): h.update(block)
    return {"name":p.name,"bytes":p.stat().st_size,"sha256":h.hexdigest()}


def read(p):
    with p.open(encoding="utf-8") as f: return json.load(f)


def failure_slim(e):
    if not isinstance(e,dict): return e
    return {k:e.get(k) for k in ("exception","message","where","status") if k in e}


def pick(obj,keys):
    if not isinstance(obj,dict): return {}
    return {k:obj[k] for k in keys if k in obj}


def field_id(w):
    if not isinstance(w,dict): return w
    return pick(w,("file","bytes","sha256"))


def extras(raw):
    if not isinstance(raw,dict): return {}
    out={}
    for k,v in raw.items():
        if isinstance(v,dict) and "failure" in v: out[k]={"failure":failure_slim(v["failure"])}
        elif k=="actual_cap_displacement": out[k]=v
        elif k=="signed_normal_chords" and isinstance(v,list):
            out[k]=None if not v else max(v,key=lambda a:a["inverse_normal_chord"])
        elif k=="seam_six_jets" and isinstance(v,list):
            best=0.; adr=None
            for row in v:
                for j,vec in row["max_by_join"].items():
                    for ii,q in enumerate(vec):
                        if q>best: best=q;adr=[row["phase"],j,ii]
            out[k]={"max_abs":best,"phase_join_jet":adr}
    return out


def ext(a):
    return pick(a,("operator","meridian","mixed","hoop","principal","area_ratio",
                   "gauss","lambda_min","lambda_max"))


def summarize(out,family=None,terminal=False):
    out=Path(out)
    result={"scope":"real per-family Run 142 files returned so far",
            "family":family,"stages":[],"fixed":[],"refit":[],"reader_errors":[]}
    for typ,pattern in (("stages","stage-[0-9][0-9].json"),("fixed","fixed-[0-9].json"),
                        ("refit","refit-[0-9].json")):
        for p in sorted(out.glob(pattern)):
            row={"identity":info(p)}
            try:
                v=read(p)
                row.update(pick(v,("family","index","status","choice","fit_merit",
                                   "incoming_merit","retained_merit")))
                for key in ("field","fit_field","start_field"):
                    if key in v: row[key]=field_id(v[key])
                if "failure" in v: row["failure"]=failure_slim(v["failure"])
                src=(v.get("true_field",{}) if typ=="fixed" else
                     v.get("fit",{}).get("independent_whole_grid",{}))
                if src:
                    row["whole_extrema"]=ext(src.get("extrema",{}))
                    row["actual_phases"]=src.get("phase_count",src.get("completed_phases"))
                    row["five_charts"]={k:pick(w,("operator","principal","area_ratio"))
                                        for k,w in src.get("charts",{}).items()}
                if typ=="stages" and v.get("choice")=="incoming-real-field":
                    row["retained_extrema"]=ext(v.get("incoming_extrema",{}))
                if typ=="stages" and "fit" in v:
                    row["training_iterations"]=len(v["fit"].get("iterations",[]))
                x=extras(v.get("optional_diagnostics",v.get("independent_diagnostics_on_retained_field")))
                if x: row["physical_diagnostics"]=x
                if "same_field_quadrature" in v:
                    row["same_field_quadrature"]=v["same_field_quadrature"]
            except Exception as e:
                row["reader_error"]={"class":type(e).__name__,"message":str(e)}
            result[typ].append(row)
    p=out/"family-return.json"
    if p.is_file():
        result["family_return"]=info(p)
        try:
            v=read(p); result["family"]=v.get("family",family)
            result["selected_field"]=field_id(v.get("selected_field"))
            result["used_unfitted_baseline"]=v.get("used_unfitted_baseline")
            term=v.get("terminal",{})
            result["terminal_status"]=pick(term,("state",))
            if "failure" in term: result["terminal_status"]["failure"]=failure_slim(term["failure"])
        except Exception as e: result["reader_errors"].append({"name":p.name,"error":str(e)})
    folder=out/"terminal"/"closed-body-mesh"
    if folder.is_dir():
        # The terminal owns its name and keys. Preserve each whole physical mesh
        # identity independently, including returned files before a later error.
        result["whole_meshes"]=[info(f) for f in sorted(folder.rglob("*"))
                                if f.is_file() and (f.name.endswith(".ply.gz") or
                                                    f.name.endswith(".npz.gz") or
                                                    f.name.endswith(".obj.gz"))]
        for p in sorted(folder.glob("*index*.json")):
            try:
                v=read(p)
                ans={"identity":info(p)}
                for k in ("completed_phases","attempted_phases","phase_errors","errors",
                          "failed_phases","extrema","meshes","detail_files","pointsha",
                          "record_count","completed_meshes","status","initial_diameter",
                          "d0","source_result","mesh_files","phase_count",
                          "true_initial_f0","all_phase_extrema"):
                    if k in v: ans[k]=v[k]
                result.setdefault("terminal_indexes",[]).append(ans)
            except Exception as e: result["reader_errors"].append({"name":p.name,"error":str(e)})
    result["observed_counts"]={k:len(result[k]) for k in ("stages","fixed","refit")}
    return result
