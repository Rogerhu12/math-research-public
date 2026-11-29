"""Publish true R816 complete physical shell and metric conclusions, original stage and mesh identities."""
import argparse
from functools import lru_cache
import itertools
import json
import hashlib
import os
import math
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'resume_20261128'))
import observe_science_output_identities as identities

runner=identities.runner
KEEP={"stage","level","family","design","status","score","error","extrema","closed_point_sha256","phase_columns","phase_rows"}


def nonspace(chars):
    return next(c for c in chars if not c.isspace())


def key_word(first,chars):
    if first!='"':
        raise ValueError("expected a stage object key")
    raw=[first]
    escaped=False
    for c in chars:
        raw.append(c)
        if not escaped and c=='"':
            return json.loads("".join(raw))
        escaped=not escaped and c=="\\"
    raise ValueError("incomplete stage key")


def value_word(first,chars,keep,count_rows):
    depth=0
    string=False
    escaped=False
    parts=[]
    count=0
    for c in itertools.chain((first,),chars):
        if not string and depth==0 and c in ",}":
            return (json.loads("".join(parts)) if keep else None),count,c
        if keep:
            parts.append(c)
        if string:
            if not escaped and c=='"':
                string=False
            escaped=not escaped and c=="\\"
        elif c=='"':
            string=True
        elif c in "[{":
            # R816 phase_rows is an outer array of actual numeric row arrays.
            if count_rows and depth==1 and c=="[":
                count+=1
            depth+=1
        elif c in "]}":
            depth-=1
    raise ValueError("incomplete scientific stage value")


def selected_fields(path,keep=KEEP):
    # Stream across even a very large optimization history. Only the named
    # small scalar fields and extremum records are accumulated in memory.
    with path.open() as fp:
        chars=itertools.chain.from_iterable(iter(lambda:fp.read(8192),""))
        if nonspace(chars)!="{":
            raise ValueError("expected an original stage object")
        data={}
        while True:
            first=nonspace(chars)
            if first=="}":
                break
            key=key_word(first,chars)
            if nonspace(chars)!=":":
                raise ValueError("expected a stage key separator")
            val,count,stop=value_word(nonspace(chars),chars,key in keep,key=="phase_rows")
            if key in keep:
                data[key]=val
            if key=="phase_rows":
                data["actual_returned_validation_phases"]=count
            if stop=="}":
                break
    return data


@lru_cache(maxsize=64)
def finite_record(name,whole_sha256):
    data=selected_fields(Path(name))
    rec={k:data[k] for k in ("stage","level","family","design","status","score",
         "closed_point_sha256","actual_returned_validation_phases") if k in data}
    rec["original_report_sha256"]=whole_sha256
    errors=data.get("error")
    if errors:
        items=errors if isinstance(errors,list) else [errors]
        if isinstance(items[0],dict):
            first=items[0]
            rec["failure"]={k:first[k] for k in ("type","where","knot") if k in first}
            rec["failure"]["returned_failure_count"]=len(items)
            message=first.get("message")
            if isinstance(message,str) and message.strip():
                rec["failure"]["first_line"]=message.strip().splitlines()[0][:240]
    columns=data.get("phase_columns",[])
    rows=data.get("phase_rows",[])
    for column in ("real_initial_gram","radial_design_gram","absolute_curvature","relative_area",
                   "nearby_ordered_normal_chord"):
        if column not in columns:
            continue
        idx=columns.index(column)
        valid=[(r[idx],r[0]) for r in rows if len(r)>idx and isinstance(r[idx],(int,float))
               and math.isfinite(r[idx]) and isinstance(r[0],(int,float)) and math.isfinite(r[0])]
        if valid:
            val,t=(min if column=="relative_area" else max)(valid,key=lambda z:z[0])
            rec[column]=dict(value=val,phase=t,finite_phase_count=len(valid))
    for k in ("D","cosine_squared"):
        z=data.get("extrema",{}).get(k)
        if isinstance(z,list) and z and isinstance(z[0],(int,float)) and math.isfinite(z[0]):
            rec[k]={"value":z[0],"scope":"fixed complete material development"}
    return rec


@lru_cache(maxsize=2)
def terminal_zip_bytes(name,size,mtime):
    digest=hashlib.sha256()
    with open(name,"rb") as fp:
        for chunk in iter(lambda:fp.read(1024*1024),b""):
            digest.update(chunk)
    return {"bytes":size,"sha256":digest.hexdigest()}


def kernel_receipt(value):
    path=Path(os.environ["R816_R780_ARCHIVE"])
    transfer=path.parent/"r816-original-r780-transport"/"transport"/(str(value["run"])+"-"+str(value["attempt"])+".json")
    receipt={}
    if transfer.exists():
        parent=json.loads(transfer.read_text())["parent_download"]
        receipt["before_science"]={"provider":parent["provider"],"bytes":parent["bytes"],
                                  "sha256":parent["full_zip_sha256"]}
    if value.get("terminal") and path.exists():
        st=path.stat()
        end=terminal_zip_bytes(str(path),st.st_size,st.st_mtime_ns)
        receipt["after_science"]=end
        start=receipt.get("before_science")
        if start:
            receipt["same_entire_input"]=start["bytes"]==end["bytes"] and start["sha256"]==end["sha256"]
    return receipt


def documents(value,note):
    records,docs=identities.documents(value,note)
    receipt=kernel_receipt(value)
    if receipt:
        records['original_r780_archive']=receipt
    root=Path(value["command"][-1])
    stages={}
    for path in sorted(root.glob("stage-*-return.json")):
        sha=identities.identity(path,root)["sha256"]
        stages[path.name]=finite_record(str(path),sha)
    if stages:
        records["finite_stage_conclusions"]=stages
    meshes={}
    for path in sorted(root.rglob("closed-geometry-index.json")):
        index=identities.identity(path,root)
        data=selected_fields(path,{"meshes","point_sha256","complete_requested_meshes"})
        rows=[{k:item[k] for k in ("phase","path","bytes","sha256","ply_bytes","ply_sha256")}
              for item in data["meshes"]]
        meshes[index["path"]]=dict(original_index=index,point=data["point_sha256"],
                       all_requested_meshes=data.get("complete_requested_meshes",False),files=rows)
    if meshes:
        records["returned_mesh_identities"]=meshes
    shell={}
    for path in sorted(root.rglob("closed-geometry-index.json")):
        v=selected_fields(path,{"initial_mesh_diameter","fixed_grip_diameter_lower_over_initial_mesh_D",
            "finite_extrema","topology","rigid_pieces","point_sha256","errors"})
        extrema=v.get("finite_extrema",{})
        chosen={}
        for key,direction in (("relative_gram_op","max"),("relative_gram_op_vs_rotational_design_E","max"),
                  ("abs_principal_curvature","max"),("minimum_annular_relative_area","min"),
                  ("maximum_ordered_inverse_normal_chord","max"),("finite_mesh_hausdorff_lower","max"),
                  ("possible_extra_contact_pairs","max"),("zero_area_triangles","max"),
                  ("minimum_face_normal_alignment","min"),("all_material_seams_maximum_sixjet_jump","max"),
                  ("fixed_negative_z_support_difference","max"),("finite_mesh_euclidean_hausdorff_lower_from_diameter","max"),
                  ("finite_mesh_euclidean_lower_from_hull_volume","max"),("finite_volume_difference","max"),
                  ("finite_centered_polar_moment_difference","max"),("sampled_held_lower_over_D0_mesh","max"),
                  ("sampled_euclidean_lower_over_D0_mesh","max")):
            if key in extrema:
                original=extrema[key]
                chosen[key]={"value":original[direction],"phase":original[direction+"_phase"]}
        top=v.get("topology",{})
        outer=v.get("rigid_pieces",{}).get("eccentric_convex_cap",{})
        shell[str(path.relative_to(root))]=dict(
            point=v.get("point_sha256"),initial_mesh_diameter=v.get("initial_mesh_diameter"),
            grip_open_axial_diameter_lower_over_D0_mesh=v.get("fixed_grip_diameter_lower_over_initial_mesh_D"),
            topology={k:top[k] for k in ("vertices","triangles","euler","components",
                 "edges_without_two_incident_faces","edges_with_inconsistent_face_orientation") if k in top},
            outer_quadrature={k:outer[k] for k in ("coarse_order","final_order","max_two_rule_world_difference",
                              "max_two_rule_normal_difference","max_quadrature_level_equation") if k in outer},
            finite_measurements=chosen)
        errors=v.get("errors",[])
        if errors:
            first=errors[0];shell[str(path.relative_to(root))]["terminal_failure"]={
                "count":len(errors),"type":first.get("type"),"where":first.get("where"),
                "first_line":str(first.get("message","")).splitlines()[0][:240] if first.get("message") else None}
    fixed={}
    for path in sorted(root.rglob("fixed-field-refinement.json")):
        data=selected_fields(path,{"family","base_point","fixed_height_words_sha256","fixed_radial_E_sha256","evaluations"})
        keys=("scale","radial","angles","minimum_cosine_squared","max_D","max_cartesian_position_vs_finest",
              "max_cartesian_sixjet_vs_finest","maximum_gram_vs_finest_fixed_F0","maximum_gram_vs_own_F0")
        rows=[{k:v[k] for k in keys if k in v} for v in data.pop("evaluations",[])]
        fixed[str(path.relative_to(root))]=dict(original=identities.identity(path,root),**data,evaluation_levels=rows)
    if fixed:
        records["frozen_field_independent_refinement"]=fixed
    if shell:
        records["physical_shell_conclusions"]=shell
    return records,docs


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--request",type=Path,required=True)
    p.add_argument("--setup-conclusion",required=True)
    args=p.parse_args()
    runner.scientific_documents=documents
    runner.publish=identities.publish
    raise SystemExit(runner.supervise(args.request,args.setup_conclusion))
